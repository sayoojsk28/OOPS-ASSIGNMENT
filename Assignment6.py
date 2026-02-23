
class Vehicle:
    def __init__(self, brand, model, rate_per_day):
        self.brand = brand
        self.model = model
        self.rate_per_day = rate_per_day
        self.is_rented = False

    def rent(self):
        if not self.is_rented:
            self.is_rented = True
            print(f"{self.brand} {self.model} has been rented.")
        else:
            print(f"{self.brand} {self.model} is already rented.")

    def return_vehicle(self):
        if self.is_rented:
            self.is_rented = False
            print(f"{self.brand} {self.model} has been returned.")
        else:
            print(f"{self.brand} {self.model} was not rented.")

    def calculate_rental_cost(self, days):
        """Polymorphic method: overridden in subclasses"""
        raise NotImplementedError("This method should be implemented in subclasses")

    def __str__(self):
        status = "Rented" if self.is_rented else "Available"
        return f"{self.brand} {self.model} ({status}) - ${self.rate_per_day}/day"


class Car(Vehicle):
    def __init__(self, brand, model, rate_per_day, insurance_fee):
        super().__init__(brand, model, rate_per_day)
        self.insurance_fee = insurance_fee

    def calculate_rental_cost(self, days):
     
        total = self.rate_per_day * days + self.insurance_fee
        return total



class Bike(Vehicle):
    def calculate_rental_cost(self, days):
       
        total = self.rate_per_day * days
        return total



def main():
    
    car1 = Car("Toyota", "Corolla", 50, 20)  
    bike1 = Bike("Yamaha", "R15", 20)        

   
    vehicles = [car1, bike1]

    
    car1.rent()
    bike1.rent()

 
    for v in vehicles:
        print(v)

    
    print(f"\nCar rental for 3 days: ${car1.calculate_rental_cost(3)}")
    print(f"Bike rental for 3 days: ${bike1.calculate_rental_cost(3)}")

    car1.return_vehicle()
    bike1.return_vehicle()

    
    for v in vehicles:
        print(v)


if __name__ == "__main__":
    main()