from abc import ABC, abstractmethod

# -------------------------
# Abstract Class
# -------------------------
class Car(ABC):

    def __init__(self, brand):
        self.brand = brand

    # Abstract method (only definition, no implementation)
    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass

    # Private method (hidden internal process)
    def __fuel_system(self):
        print("Fuel system activated")

    # Public method
    def drive(self):
        self.__fuel_system()   # calling hidden method
        print(self.brand, "car is moving 🚗")


# -------------------------
# Child Class (Implementation)
# -------------------------
class BMW(Car):

    def start_engine(self):
        print(self.brand, "engine started with Push Button 🔘")

    def stop_engine(self):
        print(self.brand, "engine stopped")


# -------------------------
# Main Program
# -------------------------
car1 = BMW("BMW")

car1.start_engine()
car1.drive()
car1.stop_engine()
                