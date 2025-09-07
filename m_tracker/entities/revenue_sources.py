import re

class RevenueSource:
    _id_counter = 1

    def __init__(self, revenue_source_name: str):
        self.revenue_source_name = revenue_source_name
        self.validate(revenue_source_name)
        self.revenue_source_id = f"R{RevenueSource._id_counter:03d}"
        RevenueSource._id_counter +=1

    def validate(self, revenue_source_name):
        # Ensure name is not empty
        if not (name := revenue_source_name.strip()):
            raise ValueError("Revenue Category name cannot be empty.")

        # Ensure max length is 35 characters
        if len(revenue_source_name) > 35:
            raise ValueError("Revenue Category name must be at most 35 characters long.")

        # Ensure it's only letters, numbers, spaces, or dashes
        if not re.match(r"^[A-Za-z0-9\s-]+$", revenue_source_name):
            raise ValueError("Revenue Source name can only contain letters, numbers, spaces, or dashes.")

        return revenue_source_name.strip()