import json
from dataclasses import dataclass, asdict
from datetime import date
from pathlib import Path

DATA_FILE = Path("expenses.json")

@dataclass
class Expense:
    amount: float
    category: str
    day: str

def load() -> list[Expense]:
    if not DATA_FILE.exists():
        return []
    return [Expense(**e) for e in json.loads(DATA_FILE.read_text())]

def save(expenses: list[Expense]) -> None:
    DATA_FILE.write_text(json.dumps([asdict(e) for e in expenses], indent=2))

def add(expenses: list[Expense]) -> None:
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Please enter a number.")
        return
    category = input("Category: ").strip().lower() or "other"
    expenses.append(Expense(amount, category, date.today().isoformat()))
    save(expenses)
    print("Saved.")

def show(expenses: list[Expense]) -> None:
    for e in expenses:
        print(f"{e.day}  {e.category:<12} ₹{e.amount:.2f}")
    print(f"Total: ₹{sum(e.amount for e in expenses):.2f}")

def main() -> None:
    expenses = load()
    while True:
        choice = input("\n1) Add  2) Show  3) Exit: ").strip()
        if choice == "1":
            add(expenses)
        elif choice == "2":
            show(expenses)
        elif choice == "3":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()