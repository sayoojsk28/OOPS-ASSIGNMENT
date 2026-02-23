
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ${self.price:.2f}"



class Cart:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        self.items.append(product)
        print(f"Added {product.name} to cart.")

    def remove_product(self, product_name):
        for product in self.items:
            if product.name.lower() == product_name.lower():
                self.items.remove(product)
                print(f"Removed {product.name} from cart.")
                return
        print(f"Product '{product_name}' not found in cart.")

    def calculate_total(self):
        total = sum(product.price for product in self.items)
        return total

    def apply_discount(self, discount_percent):
        total = self.calculate_total()
        discount_amount = total * (discount_percent / 100)
        total_after_discount = total - discount_amount
        return total_after_discount

    def show_cart(self):
        if not self.items:
            print("Cart is empty.")
            return
        print("\nCart Items:")
        for product in self.items:
            print("-", product)
        print(f"Total: ${self.calculate_total():.2f}")



def main():
  
    p1 = Product("Laptop", 1200)
    p2 = Product("Headphones", 150)
    p3 = Product("Mouse", 50)

 
    cart = Cart()


    cart.add_product(p1)
    cart.add_product(p2)
    cart.add_product(p3)


    cart.show_cart()


    cart.remove_product("Headphones")
    cart.show_cart()


    discount_total = cart.apply_discount(10)  
    print(f"\nTotal after 10% discount: ${discount_total:.2f}")


if __name__ == "__main__":
    main()