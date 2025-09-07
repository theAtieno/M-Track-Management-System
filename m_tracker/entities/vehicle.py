import re

class Vehicle:
    REQUIRED_FIELDS = ["vehicle_id", "model", "capacity", "year", "sacco_id"]

    def __init__(self, vehicle_id: str, model: str, capacity: int, year: int, sacco_id: int):
        self.vehicle_id = vehicle_id
        self.model = model
        self.capacity = capacity
        self.year = year
        self.sacco_id = sacco_id
        self.validate()

    def validate(self):
        # Check all fields are present
        if not all([self.vehicle_id, self.model, self.capacity, self.year]):
            raise ValueError(f"All vehicle details {Vehicle.REQUIRED_FIELDS} are required")

        # Validate capacity
        if not isinstance(self.capacity, int) or self.capacity <= 0:
            raise ValueError("Capacity must be a positive integer")

        # Validate year
        if not isinstance(self.year, int) or self.year < 2007:
            raise ValueError("Year must be a valid integer >= 2007")

        # Validate Vehicle ID matches Kenyan number plate pattern
        pattern = r"^[K][A-Z]{2} \d{3}[A-Z]$"
        if not re.match(pattern, self.vehicle_id):
            raise ValueError("vehicle_id must be a valid Kenyan number plate (e.g., 'KAA 123X')")

    def show(self):
        return f"{self.vehicle_id} - {self.model} ({self.year}, Capacity: {self.capacity}, Sacco ID: {self.sacco_id})"

