# Day 53 – GUI Calculator (Tkinter)
## What it does
A desktop calculator(tkinter) that adds, subtracts, multiplies and divides two numbers.
- Type two numbers, click one symbol '+ - * /' and the answer shows the 2 decimals.
- Letters or an empty box -> "Please Enter two Valid Numbers".
- Dividing by 0 -> "Numbers Can't be Divided by Zero".
## How to run
No packages to install: tkinter comes with python.
```
cd 'Day 53'
python -m venv venv
venv\Scripts\activate
python calculator.py
```
## Sample output
The window shows top to bottom:
 1. Two entry boxes for the numbers.
 2. A row of buttons: + - * /.
 3. A label with the answers.
```
Input: 90 and 7, click / = Answer: 12.86
Input: 50 and 0, click / = Numbers can't be divided by zero.
Input: abc and 2 click any symbols: Please Enter two Valid Numbers.
``` 
## What I learned
- tk.Tk() makes the window; mainloop():keeps it open and waits for clicks.
- Entry.get(): It always shows text so for turning it to number we use float.
- Button(..., command=add):no'()', so the function runs on click, not at start.
- pack(): places widgets, side="left" puts them in a row.
- Frame is an invisible box that groups the buttons into one row.
- :.2f shows 2 decimals(12.86, not 12.857142851...)
## Bugs I fixed
- try/except around the window code caught nothing moved it **inside** each function.
- Dividing by 0 needed its own exception called "ZeroDivisionError".
