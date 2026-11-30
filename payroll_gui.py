"""Payroll Calculator - Python OOP Version (Tkinter GUI)"""

import tkinter as tk
from tkinter import messagebox


class Payroll:
    """Stores employee payroll details and calculates the results."""

    def __init__(self, name, basic_salary, allowance, deduction):
        self.name = name
        self.basic_salary = basic_salary
        self.allowance = allowance
        self.deduction = deduction

    def calculate_gross_salary(self):
        return self.basic_salary + self.allowance

    def calculate_net_salary(self):
        return self.calculate_gross_salary() - self.deduction


class PayrollApp:
    """Builds the graphical interface and handles user actions."""

    def __init__(self, root):
        self.root = root
        self.root.title("Payroll Calculator - Python OOP")
        self.root.geometry("440x540")
        self.root.resizable(False, False)
        self.root.configure(bg="#f2f5f9")

        tk.Label(
            root, text="PAYROLL CALCULATOR", font=("Arial", 18, "bold"),
            bg="#f2f5f9", fg="#17324d"
        ).pack(pady=(18, 12))

        self.name_var = tk.StringVar()
        self.basic_var = tk.StringVar()
        self.allowance_var = tk.StringVar()
        self.deduction_var = tk.StringVar()

        self.add_field("Employee Name", self.name_var)
        self.add_field("Basic Salary (₱)", self.basic_var)
        self.add_field("Allowance (₱)", self.allowance_var)
        self.add_field("Deduction (₱)", self.deduction_var)

        tk.Button(
            root, text="Calculate Payroll", command=self.calculate,
            font=("Arial", 11, "bold"), bg="#2463a6", fg="white",
            activebackground="#174b82", activeforeground="white",
            relief="flat", padx=12, pady=9
        ).pack(pady=15)

        self.result = tk.Label(
            root, text="Your payroll result will appear here.",
            font=("Arial", 11), bg="white", fg="#17324d",
            justify="left", anchor="w", padx=16, pady=14,
            width=39, height=8, relief="groove"
        )
        self.result.pack(padx=20, fill="x")

        tk.Button(
            root, text="Clear", command=self.clear,
            font=("Arial", 10), bg="#dce5ef", fg="#17324d",
            relief="flat", padx=15, pady=6
        ).pack(pady=12)

    def add_field(self, label_text, variable):
        frame = tk.Frame(self.root, bg="#f2f5f9")
        frame.pack(fill="x", padx=28, pady=5)
        tk.Label(
            frame, text=label_text, font=("Arial", 10),
            bg="#f2f5f9", fg="#243b53", width=18, anchor="w"
        ).pack(side="left")
        tk.Entry(
            frame, textvariable=variable, font=("Arial", 10), width=22
        ).pack(side="right", ipady=4)

    @staticmethod
    def money(value):
        return f"₱{value:,.2f}"

    def calculate(self):
        name = self.name_var.get().strip()
        try:
            basic = float(self.basic_var.get())
            allowance = float(self.allowance_var.get())
            deduction = float(self.deduction_var.get())
            if not name:
                raise ValueError("Enter the employee name.")
            if min(basic, allowance, deduction) < 0:
                raise ValueError("Amounts must not be negative.")
        except ValueError as error:
            messagebox.showerror(
                "Invalid Input",
                str(error) if str(error) == "Enter the employee name."
                or str(error) == "Amounts must not be negative."
                else "Enter a name and valid non-negative numbers for all amounts."
            )
            return

        payroll = Payroll(name, basic, allowance, deduction)
        gross = payroll.calculate_gross_salary()
        net = payroll.calculate_net_salary()

        output = (
            "PAYROLL RESULT\n"
            "--------------------------------\n"
            f"Employee Name : {payroll.name}\n"
            f"Basic Salary  : {self.money(payroll.basic_salary)}\n"
            f"Allowance     : {self.money(payroll.allowance)}\n"
            f"Deduction     : {self.money(payroll.deduction)}\n"
            "--------------------------------\n"
            f"Gross Salary  : {self.money(gross)}\n"
            f"Net Salary    : {self.money(net)}"
        )
        self.result.config(text=output)

    def clear(self):
        self.name_var.set("")
        self.basic_var.set("")
        self.allowance_var.set("")
        self.deduction_var.set("")
        self.result.config(text="Your payroll result will appear here.")


if __name__ == "__main__":
    window = tk.Tk()
    app = PayrollApp(window)
    window.mainloop()
