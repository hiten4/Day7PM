from part_a_finance_calculator import (
    get_float_input,
    get_str_input,
    validate_inputs,
    calculate_financials,
    format_inr,
)


def financial_health_score(fin: dict, savings_goal: float) -> tuple[int, str]:
    """
    Calculate a financial health score (0-100) based on three components.

    Scoring breakdown:
      - Rent ratio  (40 pts): < 30% → full marks, scales down to 0 at 60%+
      - Savings rate(40 pts): goal ≥ 20% → full marks, scales proportionally
      - Disposable  (20 pts): disposable > 20% of net → full marks

    Returns (score: int, grade: str).
    """
    # Rent component (40 points)
    rent_ratio = fin["rent_ratio"]
    if rent_ratio < 30:
        rent_score = 40
    elif rent_ratio >= 60:
        rent_score = 0
    else:
        rent_score = int(40 * (60 - rent_ratio) / 30)

    # Savings component (40 points)
    savings_score = min(40, int(40 * (savings_goal / 20)))

    # Disposable component (20 points)
    disposable_pct = (
        (fin["disposable_income"] / fin["net_salary"]) * 100
        if fin["net_salary"] > 0
        else 0
    )
    if disposable_pct >= 20:
        disposable_score = 20
    elif disposable_pct <= 0:
        disposable_score = 0
    else:
        disposable_score = int(20 * disposable_pct / 20)

    total = rent_score + savings_score + disposable_score

    if total >= 80:
        grade = "Excellent 🟢"
    elif total >= 60:
        grade = "Good 🟡"
    elif total >= 40:
        grade = "Fair 🟠"
    else:
        grade = "Needs Attention 🔴"

    return total, grade


def collect_employee_data(label: str) -> tuple:
    """Collect and validate financial data for one employee. Returns a tuple of inputs."""
    print(f"\n--- Employee {label} ---")
    employee_name = get_str_input("  Name              : ")

    while True:
        annual_salary = get_float_input("  Annual Salary (₹) : ")
        tax_bracket = get_float_input("  Tax Bracket (%)   : ")
        monthly_rent = get_float_input("  Monthly Rent (₹)  : ")
        savings_goal = get_float_input("  Savings Goal (%)  : ")

        errors = validate_inputs(annual_salary, tax_bracket, monthly_rent, savings_goal)
        if not errors:
            break
        for error in errors:
            print(f"  ✗ {error}")
        print("  Please re-enter.\n")

    return employee_name, annual_salary, tax_bracket, monthly_rent, savings_goal


def print_comparison_table(
    emp1: tuple, fin1: dict, score1: tuple,
    emp2: tuple, fin2: tuple, score2: tuple,
) -> None:
    """Print a side-by-side comparison table for two employees."""
    name1, sal1, tax1, rent1, sav1 = emp1
    name2, sal2, tax2, rent2, sav2 = emp2
    s1, g1 = score1
    s2, g2 = score2

    col = 22  # column width

    def row(label: str, v1: str, v2: str) -> None:
        print(f"  {label:<20} {v1:>{col}} {v2:>{col}}")

    border = "═" * (2 + 20 + col + col + 4)
    divider = "─" * (2 + 20 + col + col + 4)

    print(f"\n{border}")
    print("           EMPLOYEE COMPARISON REPORT")
    print(border)
    row("", name1, name2)
    print(divider)
    row("Annual Salary", format_inr(sal1), format_inr(sal2))
    row("Monthly Gross", format_inr(fin1["monthly_gross"]), format_inr(fin2["monthly_gross"]))
    row(f"Tax ({tax1:.1f}% / {tax2:.1f}%)", format_inr(fin1["tax_deduction"]), format_inr(fin2["tax_deduction"]))
    row("Net Salary", format_inr(fin1["net_salary"]), format_inr(fin2["net_salary"]))
    row("Rent", format_inr(rent1), format_inr(rent2))
    row("Rent Ratio", f"{fin1['rent_ratio']:.1f}%", f"{fin2['rent_ratio']:.1f}%")
    row("Savings", format_inr(fin1["savings_amount"]), format_inr(fin2["savings_amount"]))
    row("Disposable", format_inr(fin1["disposable_income"]), format_inr(fin2["disposable_income"]))
    print(divider)
    row("Health Score", f"{s1}/100 ({g1})", f"{s2}/100 ({g2})")
    print(border)


def main() -> None:
    """Collect data for 2 employees, then display comparison with health scores."""
    print("\n=== Extended Finance Calculator (Part B) ===")

    emp1_data = collect_employee_data("1")
    emp2_data = collect_employee_data("2")

    _, sal1, tax1, rent1, sav1 = emp1_data
    _, sal2, tax2, rent2, sav2 = emp2_data

    fin1 = calculate_financials(sal1, tax1, rent1, sav1)
    fin2 = calculate_financials(sal2, tax2, rent2, sav2)

    score1 = financial_health_score(fin1, sav1)
    score2 = financial_health_score(fin2, sav2)

    print_comparison_table(emp1_data, fin1, score1, emp2_data, fin2, score2)


if __name__ == "__main__":
    main()
