import re

from .vehicle import Vehicle

class Sacco:
    _id_counter = 1

    def __init__(self, sacco_name: str):
        self.sacco_name = sacco_name
        self.sacco_id = f"S{Sacco._id_counter:03d}"
        Sacco._id_counter += 1

    def validate(self, sacco_name):
        # Ensure name is not empty
        if not (name := sacco_name.strip()):
            raise ValueError("Sacco name cannot be empty.")

        # Ensure max length is 12 characters
        if len(sacco_name) > 12:
            raise ValueError("Sacco name must be at most 12 characters long.")

        # Ensure it's only letters, numbers, spaces, or dashes
        if not re.match(r"^[A-Za-z0-9\s-]+$", sacco_name):
            raise ValueError("Expense category name can only contain letters, numbers, spaces, or dashes.")

        return sacco_name.strip()