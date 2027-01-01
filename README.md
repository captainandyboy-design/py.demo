# 💰 Expense Tracker

A simple command-line app to record and view daily expenses, built with Python.

## Features
- Add an expense with amount and category
- View all expenses with dates
- See the total amount spent
- Data is saved in a JSON file, so it stays after you close the app

## Requirements
- Python 3.9 or higher
- No external libraries

## How to Run
```bash
git clone https://github.com/YOUR_USERNAME/expense-tracker.git
cd expense-tracker
python expense_tracker.py
```

## Example
```
1) Add  2) Show  3) Exit: 1
Amount: 120
Category: food
Saved.
```

## Concepts Used
- Dataclasses and type hints
- File handling with `pathlib`
- JSON read and write
- Error handling

## Future Improvements
- [ ] Category-wise total
- [ ] Delete an expense
- [ ] Monthly report
