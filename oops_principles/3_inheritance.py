# Inheritance

# Creating of new class (sub-class or derived class) based on existing class (super-class or base class)

# representation of Inheritance
# - A Car is-a Vehicle
# - A Bike is-a Vehicle

# Creating Super Class Vehicle
class Vehicle:

    def __init__(self, brand, model, year, vehicle_type):
        self.brand = brand
        self.model = model
        self.year = year
        self.vehicle_type = vehicle_type

    def start(self):
        print(f"{self.vehicle_type} is starting")
    
    def stop(self):
        print(f"{self.vehicle_type} is stoping")

# Crating a sub-class Car
class Car(Vehicle):
    vehicle = "Car"
    def __init__(self, brand, model, year, number_of_wheels, number_of_doors):
        super().__init__(brand, model, year,Car.vehicle)

        self.number_of_wheels = number_of_wheels
        self.number_of_doors = number_of_doors
         

# Crating a sub-class Bike
class Bike(Vehicle):
    vehicle = "Bike"
    def __init__(self, brand, model, year, number_of_wheels):
        super().__init__(brand, model ,year,Bike.vehicle)

        self.number_of_wheels = number_of_wheels

car = Car("Ford", "Focus", 2008, 4, 5)
bike = Bike("Honda", "Scoopy", 2018, 2)

print(car.__dict__)
print(bike.__dict__)

car.start()
bike.start()
    
