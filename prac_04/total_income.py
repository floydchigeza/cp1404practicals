"""
CP1404/CP5632 Practical
Starter code for cumulative total income program
"""
from prac_03.capitalist_conrad import number_of_days


def main():
    """Display income report for incomes over a given number of number_of_months_worked."""
    incomes = []
    number_of_months_worked = int(input("How many number of months worked? "))

    for month in range(1, number_of_months_worked + 1):
        income = float(input(f"Enter income for month {month} : "))
        incomes.append(income)

    display_income_report(incomes, number_of_months_worked)

def display_income_report(incomes, number_of_months_worked):
    print("\nIncome Report\n-------------")
    total = 0
    for month in range(1, number_of_months_worked + 1):
        income = incomes[month - 1]
        total += income
    print("Month {:2} - Income: ${:10.2f} Total: ${:10.2f}".format(month, income, total))



main()
