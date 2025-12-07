# Polymorphism

# Many Forms 
# Polymorphism allows methods to do different things based on the object it is acting upon.
# It allows objects of different classes to be treated as objects of a common super class, enabling a single interface to represent different behaviors.

# Super Class Vehicle
class  Vehilce:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def start(self):
        print("Vehicle is starting")
    
    def stop(self):
        print("Vehicle is stopping")

# sub-class Car
class Car(Vehilce):
    def __init__(self,brand, model, year, number_of_wheels):
        super().__init__(brand,year,model)

        self.number_of_wheels = number_of_wheels

    def start(self):
        print("Car is starting")

    def stop(self):
        print("Car is stopping")

# sub-class Bike
class Bike(Vehilce):
    def __init__(self, brand,model, year, number_of_wheels):
        super().__init__(brand, model, year)
        self.number_of_wheels = number_of_wheels
    
    def start(self):
        print("Bike is starting")

    def stop(self):
        print("Bike is stopping")


class Plane(Vehilce):
    def __init__(self, brand,model, year, number_of_wheels):
        super().__init__(brand, model, year)
        self.number_of_wheels = number_of_wheels
    
    def start(self):
        print("Plane is starting")

    def stop(self):
        print("Plane is stopping")

vehicles: list[Vehilce] = [
    Car("Ford", "Focus", 2008, 4),
    Bike("Honda", "Scoopy", 2018, 2),
    Plane("Kingfisher", "sliverton", 2015, 16)
]


for vehicle in vehicles:
     print(f"Inspecting vehicle {vehicle.brand} {vehicle.model} {vehicle.year} ({type(vehicle).__name__})")
     vehicle.start()
     vehicle.stop()
    # if isinstance(vehicle, Car):
    #     print(f"Inspecting vehicle {vehicle.brand} {vehicle.model} {vehicle.year} ({type(vehicle).__name__})")
    #     vehicle.start()
    #     vehicle.stop()
    #     print("-----")
    # elif isinstance(vehicle, Bike):
    #     print(f"Inspecting vehicle {vehicle.brand} {vehicle.model} {vehicle.year} ({type(vehicle).__name__})")
    #     vehicle.start()
    #     vehicle.stop()
    #     print("-----")
    # else:
    #     Exception("Invalid Vehicle Object")