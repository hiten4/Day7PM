def get_float_input(prompt: str) -> float:
    """Prompt the user and return a validated float input."""
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("  ✗ Invalid input. Please enter a numeric value.")


def get_str_input(prompt: str) -> str:
    """Prompt the user and return a non-empty string input."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  ✗ Name cannot be empty.")


def validate_inputs(
    annual_salary: float,
    tax_bracket: float,
    monthly_rent: float,
    savings_goal: float,
) -> list[str]:
    """
    Validate all financial inputs against business rules.

    Returns a list of error messages (empty list means all valid).
    """
    errors = []
    if annual_salary <= 0:
        errors.append("Annual salary must be greater than 0.")
    if not (0 <= tax_bracket <= 50):
        errors.append("Tax bracket must be between 0% and 50%.")
    if monthly_rent <= 0:
        errors.append("Monthly rent must be greater than 0.")
    if not (0 <= savings_goal <= 100):
        errors.append("Savings goal must be between 0% and 100%.")
    return errors


def format_inr(amount: float) -> str:
    """Format a number in Indian Rupee style (lakhs/crores with ₹ symbol)."""
    # Handle negative values
    negative = amount < 0
    amount = abs(amount)

    # Split into integer and decimal parts
    int_part = int(amount)
    dec_part = round((amount - int_part) * 100)

    s = str(int_part)
    # Indian formatting: last 3 digits, then groups of 2
    if len(s) <= 3:
        formatted = s
    else:
        last_three = s[-3:]
        rest = s[:-3]
        groups = []
        while len(rest) > 2:
            groups.append(rest[-2:])
            rest = rest[:-2]
        groups.append(rest)
        formatted = ",".join(reversed(groups)) + "," + last_three

    result = f"₹{'-' if negative else ''}{formatted}.{dec_part:02d}"
    return result


def calculate_financials(
    annual_salary: float,
    tax_bracket: float,
    monthly_rent: float,
    savings_goal: float,
) -> dict:
    """
    Compute all financial breakdown values.

    Returns a dictionary of calculated fields.
    """
    monthly_gross = annual_salary / 12
    tax_deduction = monthly_gross * (tax_bracket / 100)
    net_salary = monthly_gross - tax_deduction
    rent_ratio = (monthly_rent / net_salary) * 100 if net_salary > 0 else 0
    savings_amount = net_salary * (savings_goal / 100)
    disposable_income = net_salary - monthly_rent - savings_amount

    return {
        "monthly_gross": monthly_gross,
        "tax_deduction": tax_deduction,
        "net_salary": net_salary,
        "rent_ratio": rent_ratio,
        "savings_amount": savings_amount,
        "disposable_income": disposable_income,
        "annual_tax": tax_deduction * 12,
        "annual_savings": savings_amount * 12,
        "annual_rent": monthly_rent * 12,
    }


def print_report(
    employee_name: str,
    annual_salary: float,
    tax_bracket: float,
    monthly_rent: float,
    savings_goal: float,
    fin: dict,
) -> None:
    """Print a formatted financial summary report to the console."""
    border = "═" * 44
    divider = "─" * 44

    print(f"\n{border}")
    print("         EMPLOYEE FINANCIAL SUMMARY")
    print(border)
    print(f"Employee        : {employee_name}")
    print(f"Annual Salary   : {format_inr(annual_salary)}")
    print(divider)
    print("Monthly Breakdown:")
    print(f"  Gross Salary  : {format_inr(fin['monthly_gross'])}")
    print(f"  Tax ({tax_bracket:.1f}%)     : {format_inr(fin['tax_deduction'])}")
    print(f"  Net Salary    : {format_inr(fin['net_salary'])}")
    print(
        f"  Rent          : {format_inr(monthly_rent)} "
        f"({fin['rent_ratio']:.1f}% of net)"
    )
    print(
        f"  Savings ({savings_goal:.1f}%) : {format_inr(fin['savings_amount'])}"
    )
    print(f"  Disposable    : {format_inr(fin['disposable_income'])}")
    print(divider)
    print("Annual Projection:")
    print(f"  Total Tax     : {format_inr(fin['annual_tax'])}")
    print(f"  Total Savings : {format_inr(fin['annual_savings'])}")
    print(f"  Total Rent    : {format_inr(fin['annual_rent'])}")
    print(border)


def main() -> None:
    """Main entry point — collect inputs, validate, calculate, and display report."""
    print("\n=== Personal Finance Calculator ===\n")

    employee_name = get_str_input("Employee Name       : ")

    while True:
        annual_salary = get_float_input("Annual Salary (₹)   : ")
        tax_bracket = get_float_input("Tax Bracket (%)     : ")
        monthly_rent = get_float_input("Monthly Rent (₹)    : ")
        savings_goal = get_float_input("Savings Goal (%)    : ")

        errors = validate_inputs(annual_salary, tax_bracket, monthly_rent, savings_goal)
        if not errors:
            break
        print("\n  Validation errors:")
        for error in errors:
            print(f"  ✗ {error}")
        print("  Please re-enter your details.\n")

    fin = calculate_financials(annual_salary, tax_bracket, monthly_rent, savings_goal)
    print_report(employee_name, annual_salary, tax_bracket, monthly_rent, savings_goal, fin)


if __name__ == "__main__":
    main()
