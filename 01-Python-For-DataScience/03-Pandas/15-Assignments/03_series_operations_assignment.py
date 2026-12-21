import pandas as pd

# Create January expenses with departments as the Series index.
january_expenses = pd.Series(
    [25000, 80000, 45000, 60000, 35000],
    index=["HR", "IT", "Sales", "Marketing", "Finance"],
    name="January Expense",
)

# Create February expenses using the same department index.
february_expenses = pd.Series(
    [28000, 95000, 42000, 55000, 40000],
    index=["HR", "IT", "Sales", "Marketing", "Finance"],
    name="February Expense",
)

# Add both months to find the total expense for each department.
total_expenses = january_expenses + february_expenses
print("Total expenses by department:")
print(total_expenses)

# Subtract January from February to find each department's change.
expense_difference = february_expenses - january_expenses
print("\nExpense difference (February - January):")
print(expense_difference)

# Increase each January expense by 5%.
january_expenses_with_increase = january_expenses * 1.05
print("\nJanuary expenses after a 5% increase:")
print(january_expenses_with_increase)

# Reduce each February expense by 10%.
february_expenses_after_reduction = february_expenses * 0.90
print("\nFebruary expenses after a 10% reduction:")
print(february_expenses_after_reduction)

# Select departments whose February expenses are greater than Rs 50,000.
departments_over_50000 = february_expenses[february_expenses > 50000]
print("\nDepartments with February expenses over Rs 50,000:")
print(departments_over_50000)

# Select departments whose February expenses are at most Rs 40,000.
departments_at_most_40000 = february_expenses[february_expenses <= 40000]
print("\nDepartments with February expenses at most Rs 40,000:")
print(departments_at_most_40000)

# Create additional expenses, including an Operations entry not in January.
additional_expenses = pd.Series(
    [2000, 5000, 10000],
    index=["HR", "IT", "Operations"],
    name="Additional Expense",
)

# Add extra expenses to January, treating missing department entries as zero.
january_with_additional_expenses = january_expenses.add(
    additional_expenses,
    fill_value=0,
)
print("\nJanuary expenses plus additional expenses:")
print(january_with_additional_expenses)

# Sum the January Series to get the total January expense.
total_january_expenses = january_expenses.sum()
print("\nTotal January expenses:")
print(total_january_expenses)

# Average the February Series to get the mean February expense.
average_february_expenses = february_expenses.mean()
print("\nAverage February expenses:")
print(average_february_expenses)