# Day 49: Student Marks Bar Chart
## What it does
- It loads the students data from students.csv.
- Using matplotlib it creates bar chart for the students according to their marks.
- A red line indicates the passing marks which is 50.
## How to run
1. Create virtual environment.
2. Activate "venv\Scripts\activate".
3. Install libraries 'pip install -r requirements.txt'.
4. Create file chart.py.
5. Run the program into virtual environment.
## Sample output
 - A bar chart will appear with 8 bars.
 - Paras, Ayush, Rizan, Subash and Sharda score high.
 - A red line crosses the bars as required passing marks where Anmol scores the 50.
 - Rest Rahul and Reeta below the red line as their scores are lower than passing marks.
## What I learned
- `plt.bar()` draws the bars, `plt.axhline(y=50)` draws a horizontal line, and `plt.show()` displays the chart.
- Column names are case-sensitive: `Name` works, `Names` gives a KeyError.
- plt.tight_layout() adjusts spacing so labels don't get cut off.
- Checking before running to have the minimal error hits and time saving.
- Using matplotlib we can make our data more readable and more attractive. 
## Planned upgrades
- Colour the bars red when marks are below 50.