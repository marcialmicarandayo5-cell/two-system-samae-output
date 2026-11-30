// Payroll Calculator - JavaScript Procedural Version (Terminal)
const readline = require("readline");

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

function ask(question) {
    return new Promise((resolve) => rl.question(question, resolve));
}

function money(value) {
    return "₱" + value.toLocaleString("en-PH", {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
}

async function main() {
    console.log("======================================");
    console.log("         PAYROLL CALCULATOR");
    console.log("======================================");

    const name = (await ask("Enter Employee Name: ")).trim();
    const basicSalary = Number(await ask("Enter Basic Salary: "));
    const allowance = Number(await ask("Enter Allowance: "));
    const deduction = Number(await ask("Enter Deduction: "));

    if (!name || ![basicSalary, allowance, deduction].every(Number.isFinite)
        || basicSalary < 0 || allowance < 0 || deduction < 0) {
        console.log("\\nInvalid input. Enter a name and valid non-negative numbers.");
        rl.close();
        return;
    }

    const grossSalary = basicSalary + allowance;
    const netSalary = grossSalary - deduction;

    console.log("\\n======================================");
    console.log("           PAYROLL RESULT");
    console.log("======================================");
    console.log("Employee Name : " + name);
    console.log("Basic Salary  : " + money(basicSalary));
    console.log("Allowance     : " + money(allowance));
    console.log("Deduction     : " + money(deduction));
    console.log("--------------------------------------");
    console.log("Gross Salary  : " + money(grossSalary));
    console.log("Net Salary    : " + money(netSalary));
    console.log("======================================");

    rl.close();
}

main();
