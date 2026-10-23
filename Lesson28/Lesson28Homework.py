class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def display_info(self):
        return f"Brand: {self.brand}, Speed: {self.speed} km/h"


class Car(Vehicle):
    def __init__(self, brand, speed, doors):
        super().__init__(brand, speed)
        self.doors = doors

    def display_info(self):
        return f"{super().display_info()}, Doors: {self.doors}"


my_car = Car("Toyota", 120, 4)

print(my_car.display_info())

print(issubclass(Car, Vehicle))