import re

class ExpenseCategory:
    _id_counter = 1
    def __init__(self, expense_category_name: str):
        self.expense_category_name = expense_category_name
        self.validate(expense_category_name)
        self.expense_category_id = f"R{ExpenseCategory._id_counter:03d}"
        ExpenseCategory._id_counter +=1

    def validate(self, expense_category_name):
        # Ensure name is not empty
        if not (name := expense_category_name.strip()):
            raise ValueError("Expense category name cannot be empty.")

        # Ensure max length is 35 characters
        if len(expense_category_name) > 35:
            raise ValueError("Expense category name must be at most 35 characters long.")

        # Ensure it's only letters, numbers, spaces, or dashes
        if not re.match(r"^[A-Za-z0-9\s-]+$", expense_category_name):
            raise ValueError("Expense category name can only contain letters, numbers, spaces, or dashes.")

        return expense_category_name.strip()


