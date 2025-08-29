
class Device:
    """A generic device with basic attributes."""
    def __init__(self, name, brand):
        self.name = name
        self.brand = brand

    def info(self):
        print(f"{self.name} by {self.brand}")


class Smartphone(Device):
    """Represents a smartphone with OS and call functionality."""
    def __init__(self, name, brand, os):
        super().__init__(name, brand)
        self.os = os

    def make_call(self, number):
        print(f"{self.name} is calling {number} using {self.os} 📱")


class Drone(Device):
    """Represents a drone with scanning capability."""
    def __init__(self, name, brand, range_km):
        super().__init__(name, brand)
        self.range_km = range_km

    def scan_area(self):
        print(f"{self.name} is scanning a {self.range_km} km radius 🚁")

# Demo
if __name__ == "__main__":
    phone = Smartphone("PixelPro", "Google", "Android")
    drone = Drone("SkyScout", "DJI", 5)

    phone.info()
    phone.make_call("+254712345678")

    drone.info()
    drone.scan_area()
