from datetime import date

from entities.sacco import Sacco
from entities.vehicle import Vehicle
from entities.route import Route
from entities.expense_category import ExpenseCategory
from entities.revenue_sources import RevenueSource
from entities.revenue import Revenue
from entities.expenses import Expense

class DataStore:
    def __init__(self):
        self.saccos = {}   
        self.vehicles = {} 
        self.routes = {}
        self.expense_categories = {}
        self.revenue_sources = {}
        self.revenue = {}
        self.expense = {}

    def add_sacco(self, 
                  sacco_name: str):
        
        for i in self.saccos.values():
             if i.sacco_name.lower() == sacco_name.lower():
                  raise ValueError(f"Sacco with name '{sacco_name}' already exists!")
            
        s = Sacco(sacco_name)
        self.saccos[s.sacco_id] = s
        return s

    def get_sacco_by_name(self, 
                          sacco_name: str):
        
        for i in self.saccos.values():
            if i.sacco_name.lower() == sacco_name.lower():
                return i
        return None

    def add_vehicle(self, 
                    vehicle_id: str, 
                    model: str, capacity: int, 
                    year: int, sacco_name: str):
        
        sacco = self.get_sacco_by_name(sacco_name)
        if not sacco:
            raise ValueError(f"Sacco '{sacco_name}' does not exist. Create it first.")

        if vehicle_id in self.vehicles:
            raise ValueError(f"Vehicle '{vehicle_id}' already exists!")

        v = Vehicle(vehicle_id, 
                    model, 
                    capacity, 
                    year, 
                    sacco.sacco_id)
        
        self.vehicles[v.vehicle_id] = v
        return v
    
    def add_route(self, 
                  route_name: str):
        
        for i in self.routes.values():
            if i.route_name.lower == route_name.lower():
                raise ValueError(f"Route with name '{route_name}' already exists!")
            
        r = Route(route_name)
        self.routes[r.route_id] = r
        return r

    def add_expense_category(self, 
                             expense_category_name: str):
        
        for i in self.expense_categories.values():
            if i.expense_category_name.lower == expense_category_name.lower():
                raise ValueError(f"Expense Category with name '{expense_category_name}' already exists!")
        ec = ExpenseCategory(expense_category_name)   
        self.expense_categories[ec.expense_category_id] = ec
        return ec 
    
    def add_revenue_source(self, 
                           revenue_source_name: str):
        
        for i in self.revenue_sources.values():
            if i.revenue_source_name.lower == revenue_source_name.lower():
                raise ValueError(f"Revenue Source with name '{revenue_source_name}' already exists!")
            
        rs = RevenueSource(revenue_source_name)   
        self.revenue_sources[rs.revenue_source_id] = rs
        return rs
    
    def add_revenue(self, 
                    day: date,
                    source_name: str, 
                    vehicle_id: str, 
                    amount: float,
                    route_name: str = None, 
                    description: str = ""):
        
        # Validate source name
        source = None
        for i in self.revenue_sources.values():
            if i.revenue_source_name.lower() == source_name.lower():
                source = i
                break
        if not source:
            raise ValueError(f"Revenue source '{source_name}' does not exist. Create it first.")

        # Validate vehicle
        if vehicle_id not in self.vehicles:
            raise ValueError(f"Vehicle '{vehicle_id}' does not exist.")

        # If source is passenger fare, route must be provided
        if source_name.lower() == "passenger fare" and not route_name:
            raise ValueError("Passenger fare must be linked to a route.")
        
        # Create revenue record
        rv = Revenue(day,
                    vehicle_id,
                    source_name, 
                    route_name, 
                    description,
                    amount)
        self.revenue[rv.revenue_id] = rv
        return rv
    
    def add_expense(
        self,
        day: date,
        vehicle_id: str,
        expense_category_name: str,
        amount: float,
        description: str = ""
        
    ):
        # Validate expense category
        category = None
        for ec in self.expense_categories.values():
            if ec.expense_category_name.lower() == expense_category_name.lower():
                category = ec
                break
        if not category:
            raise ValueError(f"Expense category '{expense_category_name}' does not exist.")

        # Validate vehicle
        if vehicle_id not in self.vehicles:
            raise ValueError(f"Vehicle '{vehicle_id}' does not exist.")

        # Create expense
        e = Expense(
            day=day,
            expense_category_id=category.expense_category_id,
            vehicle_id=vehicle_id,
            description=description,
            amount=amount
        )
        self.expense[e.expense_id] = e
        return e    