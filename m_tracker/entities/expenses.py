import uuid
from datetime import date

class Expense:
    def __init__(self, 
                 day: date,
                 vehicle_id: str,
                 expense_category_id,
                 amount: float,
                 description: str = ""): 
                
        # Unique ID for each revenue record
        self.expense_id = f"REV{uuid.uuid4().hex[:6].upper()}"
        self.vehicle_id = vehicle_id
        self.day = day
        self.expense_category_id = expense_category_id
        self.description = description
        self.amount = amount
        

    def show(self):
        return (
            f"<Expense {self.expense_id}: {self.amount} on {self.day} | "
            f"Category: {self.expense_category_id}, Vehicle: {self.vehicle_id}>"
        )