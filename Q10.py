class Vehicle:
    vehicle_count = 0

    def __init__(self):
        Vehicle.vehicle_count += 1

v1 = Vehicle()
v2 = Vehicle()
v3 = Vehicle()

print("Total Vehicles:", Vehicle.vehicle_count)