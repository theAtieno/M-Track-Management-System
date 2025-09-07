from entities.sacco import Sacco
from entities.vehicle import Vehicle

sacco1 = Sacco("Transline")
sacco2 = Sacco("Eacy Coach")


# main.py
from entities.sacco import Sacco
from entities.vehicle import Vehicle

sacco = Sacco("Transline")
sacco2 = Sacco("Eacy Coach")

# Add vehicles
v1 = Vehicle("KDE 089R", "Toyota Hiace", 14, 2020)
v2 = Vehicle("KBJ 456Y", "Nissan Caravan", 16, 2019)

sacco.add_vehicle(v1)
sacco.add_vehicle(v2)

print(sacco.sacco_name)
print(sacco.vehicles)