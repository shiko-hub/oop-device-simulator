# Base class
class Vehicle:
    """Generic vehicle with a move method."""
    def move(self):
        print("Vehicle is moving...")

# Subclass: Car
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

# Subclass: Plane
class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

# Polymorphic function
def travel(vehicle):
    """Accepts any vehicle and calls its move method."""
    vehicle.move()

# Demo
if __name__ == "__main__":
    my_car = Car()
    my_plane = Plane()

    travel(my_car)
    travel(my_plane)
