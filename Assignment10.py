class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ${self.price:.2f}"


class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menu = []

    def add_menu_item(self, item):
        self.menu.append(item)

    def show_menu(self):
        print(f"\nMenu for {self.name}:")
        for i, item in enumerate(self.menu, start=1):
            print(f"{i}. {item}")


class Customer:
    def __init__(self, name):
        self.name = name
        self.orders = []

    def place_order(self, order):
        self.orders.append(order)
        print(f"\n{self.name} placed order {order.order_id} at {order.restaurant.name}")


class Order:
    order_counter = 1

    def __init__(self, restaurant, items, tax_percent=5, coupon_discount=0):
        self.order_id = Order.order_counter
        Order.order_counter += 1
        self.restaurant = restaurant
        self.items = items
        self.tax_percent = tax_percent
        self.coupon_discount = coupon_discount
        self.status = "Pending"

    def calculate_total(self):
        subtotal = sum(item.price for item in self.items)
        tax = subtotal * (self.tax_percent / 100)
        total = subtotal + tax - self.coupon_discount
        return max(total, 0)

    def apply_coupon(self, discount):
        self.coupon_discount = discount

    def update_status(self, new_status):
        self.status = new_status

    def show_order(self):
        print(f"\nOrder ID: {self.order_id}")
        print(f"Restaurant: {self.restaurant.name}")
        print("Items:")
        for item in self.items:
            print("-", item)
        print(f"Status: {self.status}")
        print(f"Total Amount: ${self.calculate_total():.2f}")


def main():
    r1 = Restaurant("Pasta Palace")
    r1.add_menu_item(MenuItem("Spaghetti", 12))
    r1.add_menu_item(MenuItem("Lasagna", 15))
    r1.add_menu_item(MenuItem("Garlic Bread", 5))

    r1.show_menu()

    customer1 = Customer("Alice")

    selected_items = [r1.menu[0], r1.menu[2]]  
    order1 = Order(r1, selected_items, tax_percent=10, coupon_discount=3)
    customer1.place_order(order1)

    order1.show_order()
    order1.update_status("Delivered")
    order1.show_order()

    selected_items2 = [r1.menu[1]] 
    order2 = Order(r1, selected_items2)
    customer1.place_order(order2)
    order2.apply_coupon(2)
    order2.show_order()


if __name__ == "__main__":
    main()