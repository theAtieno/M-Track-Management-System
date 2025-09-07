import re

class Route:
       _id_counter = 1
       
       def __init__(self, route_name: str):
        self.route_name = route_name
        self.validate(route_name)
        self.route_id = f"R{Route._id_counter:03d}"
        Route._id_counter += 1

       def validate(self, route_name):
           # Ensure name is not empty
        if not (name := route_name.strip()):
            raise ValueError("Route name cannot be empty.")

        # Ensure max length is 35 characters
        if len(route_name) > 35:
            raise ValueError("Route name must be at most 35 characters long.")

        # Ensure it's only letters, numbers, spaces, or dashes
        if not re.match(r"^[A-Za-z0-9\s-]+$", route_name):
            raise ValueError("Route name can only contain letters, numbers, spaces, or dashes.")

        return route_name.strip()
           
           