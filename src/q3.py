"""
This question has two parts:
Part 1: Please implement these stub functions to match the documentation.
It will be useful to use a dict to store the "threshold" for each tax bracket,
and use an appropriate control structure to go over it and find the right tax bracket.
Part 2: The California, New York, and Federal tax functions should have code in common.
Factor it out into a helper function, so that the code is not repeated, but the functionality
remains the same.
As always, make sure to implement tests in the tests directory.
"""
# Relevant information:
# Federal income tax rates:  https://www.irs.gov/filing/federal-income-tax-rates-and-brackets
# California income tax rates: https://www.hrblock.com/tax-center/filing/states/california-tax-rates
# Massachusetts income tax rate: 5% for everyone
# New York state income tax rates: https://www.nerdwallet.com/article/taxes/new-york-state-tax
def helper_func(income: int, brackets: dict[int, float]) -> float:
    """Compute progressive income tax given bracket thresholds and rates."""
    thresholds = sorted(brackets.keys())
    tax = 0.0
    i = 0
    while i < len(thresholds):
        lower = thresholds[i]
        rate = brackets[lower]
        if i + 1 < len(thresholds):
            upper = thresholds[i + 1]
        else:
            upper = income
        if income <= lower:
            break
        if income < upper:
            money = income - lower
        else:
            money = upper - lower
        tax += money * rate
        i += 1
    return tax
def income_tax_fed(income: int) -> float:
    """Calculates the amount of federal income tax paid by somebody in the United States
   
    Parameters
    ----------
    income : int
        A person's annual income (before tax)
   
    Returns
    -------
    float
        The amount of federal income tax they pay
    """
    brackets = {
        0: 0.10,
        11600: 0.12,
        47150: 0.22,
        100525: 0.24,
        191950: 0.32,
        243725: 0.35,
        609350: 0.37,
    }
    return helper_func(income, brackets)
   
def income_tax_ca(income: int) -> float:
    """Calculates the amount of state income tax paid by somebody who lives in California
   
    Parameters
    ----------
    income : int
        A person's annual income (before taxes)
   
    Returns
    -------
    float
        The amount of CA state tax they pay if they live in California
    """
    brackets = {
        0: 0.01,
        10756: 0.02,
        25499: 0.04,
        40245: 0.06,
        55866: 0.08,
        70606: 0.093,
        360659: 0.103,
        432787: 0.113,
        721314: 0.123,
    }
    return helper_func(income, brackets)
def income_tax_ma(income: int) -> float:
    """Calculates the amount of state income tax paid by somebody who lives in Massachusetts
   
    Parameters
    ----------
    income : int
        A person's annual income (before taxes)
   
    Returns
    -------
    float
        The amount of MA state tax they pay if they live in Masachusetts
    """
    return income * 0.05
def income_tax_ny(income: int) -> float:
    """Calculates the amount of state income tax paid by somebody who lives in New York state
   
    Parameters
    ----------
    income : int
        A person's annual income (before taxes)
   
    Returns
    -------
    float
        The amount of MA state tax they pay if they live in New York state
    """
    if income <= 8500:
        return income * 0.04
    if income <= 11700:
        return 8500 * 0.04 + (income - 8500) * 0.045
    if income <= 13900:
        return (
            8500 * 0.04
            + (11700 - 8500) * 0.045
            + (income - 11700) * 0.0525
        )
    base = 8500 * 0.04 + (11700 - 8500) * 0.045 + (13900 - 11700) * 0.0525
    base = round(base)
    return base + (income - 13900) * 0.055
def calculate_income_tax() -> None:
    """
    1. Ask the user to input their state (CA for California, MA for Massachusetts, NY for New York)
    2. Ask the user to input an annual income
    3. Print a sentence formatted like this: "Your income is XX before tax
    and XX after tax. You pay XX income tax."
    4. Handle invalid unit inputs gracefully
    """
    state_ok = False
    state = ""
    while not state_ok:
        state = input("Enter your state (CA, MA, NY): ").upper()
        if state not in ("CA", "MA", "NY"):
            print("Invalid state. Please enter CA, MA, or NY.")
        else:
            state_ok = True
    income_ok = False
    income = 0
    while not income_ok:
        income_str = input("Enter your annual income: ")
        if income_str.isdigit():
            income = int(income_str)
            income_ok = True
        else:
            print("Invalid income. Please enter a whole number.")
    fed_tax = income_tax_fed(income)
    if state == "CA":
        state_tax = income_tax_ca(income)
    elif state == "MA":
        state_tax = income_tax_ma(income)
    else:
        state_tax = income_tax_ny(income)
    total_tax = fed_tax + state_tax
    after_tax = income - total_tax
    print(
        f"Your income is ${income:,.2f} before tax and ${after_tax:,.2f} after tax. "
        f"You pay ${total_tax:,.2f} income tax.")