import uuid
from datetime import date

class Revenue:
    def __init__(self, 
                 day: date,
                 source_name: str,
                 vehicle_id: str,
                 amount: float,
                 route_name: str = None, 
                 description: str = ""): 
                
        # Unique ID for each revenue record
        self.revenue_id = f"REV{uuid.uuid4().hex[:6].upper()}"
        self.vehicle_id = vehicle_id
        self.day = day
        self.source_name = source_name
        self.route_name = route_name
        self.description = description
        self.amount = amount
        

    def show(self):
        return (f"<Revenue {self.revenue_id}: {self.amount} "
                f"Vehicle={self.vehicle_id} Source={self.source_name} "
                f"Route={self.route_name or 'N/A'} Date={self.day}>")

