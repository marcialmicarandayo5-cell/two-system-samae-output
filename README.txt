TWO SYSTEMS, SAME OUTPUT
Payroll Calculator Project

SYSTEM 1
JavaScript procedural programming in the terminal.

SYSTEM 2
Python object-oriented programming (OOP) with a Tkinter graphical user interface (GUI).

Both programs use the same formula:
Gross Salary = Basic Salary + Allowance
Net Salary = Gross Salary - Deduction

Example input:
Employee Name: Ian
Basic Salary: 20000
Allowance: 2000
Deduction: 1000

Expected result in both programs:
Gross Salary: ₱22,000.00
Net Salary: ₱21,000.00

REQUIREMENTS
- JavaScript version: Install Node.js.
- Python GUI version: Install Python 3. Tkinter is included with many standard Python installations.

HOW TO RUN ON WINDOWS

1. JavaScript terminal version
   - Open the javascript_terminal folder.
   - Click the folder address bar, type cmd, and press Enter.
   - Run: node payroll.js
   - Enter the employee information when prompted.

2. Python GUI version
   - Open the python_gui folder.
   - Open a terminal/command prompt in that folder.
   - Run: python payroll_gui.py
   - If `python` does not work, try: py payroll_gui.py
   - Enter the employee details in the window and click Calculate Payroll.

NOTES
- Enter amounts as numbers, such as 20000 or 20000.50. Do not enter commas or the ₱ symbol.
- Both programs accept non-negative amounts. Net salary can be negative if deductions exceed gross salary.
- This is a simple learning project, not a full payroll or tax-compliance system.
