#Command-line Bank Management System (Python + SQLite)
import sqlite3
from decimal import Decimal, InvalidOperation


class Bank:
    def __init__(self, path: str = "bank.db") -> None:
        self.db = sqlite3.connect(path)
        with self.db:
            self.db.execute("""CREATE TABLE IF NOT EXISTS accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                balance INTEGER NOT NULL DEFAULT 0)""")  # stored in paise

    def create(self, name: str) -> int:
        if not name:
            raise ValueError("Name is required.")
        with self.db:
            return self.db.execute("INSERT INTO accounts (name) VALUES (?)", (name,)).lastrowid

    def get(self, acc: int) -> tuple[str, int]:
        row = self.db.execute("SELECT name, balance FROM accounts WHERE id = ?", (acc,)).fetchone()
        if row is None:
            raise ValueError("Account not found.")
        return row

    def _change(self, acc: int, paise: int) -> None:
        _, balance = self.get(acc)
        if balance + paise < 0:
            raise ValueError("Insufficient balance.")
        self.db.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (paise, acc))

    def deposit(self, acc: int, paise: int) -> None:
        with self.db:
            self._change(acc, paise)

    def withdraw(self, acc: int, paise: int) -> None:
        with self.db:
            self._change(acc, -paise)

    def transfer(self, src: int, dst: int, paise: int) -> None:
        if src == dst:
            raise ValueError("Choose two different accounts.")
        with self.db:  # both succeed or both are cancelled
            self._change(src, -paise)
            self._change(dst, paise)


def ask_amount() -> int:
    try:
        amount = Decimal(input("Amount: ").strip())
    except InvalidOperation:
        raise ValueError("Enter a valid amount.")
    if not amount.is_finite() or not 0 < amount <= 10_000_000 or amount.as_tuple().exponent < -2:
        raise ValueError("Enter an amount from 0.01 to 10000000.")
    return int(amount * 100)


def ask_account(label: str = "Account number") -> int:
    text = input(f"{label}: ").strip()
    if not text.isdecimal() or len(text) > 9:
        raise ValueError("Enter a valid account number.")
    return int(text)


def main() -> None:
    bank = Bank()
    while True:
        print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Balance 6.Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                print("Account number:", bank.create(input("Name: ").strip()))
            elif choice == "2":
                bank.deposit(ask_account(), ask_amount())
                print("Deposited.")
            elif choice == "3":
                bank.withdraw(ask_account(), ask_amount())
                print("Withdrawn.")
            elif choice == "4":
                bank.transfer(ask_account("From"), ask_account("To"), ask_amount())
                print("Transferred.")
            elif choice == "5":
                name, paise = bank.get(ask_account())
                print(f"{name}: Rs {paise / 100:.2f}")
            elif choice == "6":
                break
            else:
                print("Invalid choice.")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
