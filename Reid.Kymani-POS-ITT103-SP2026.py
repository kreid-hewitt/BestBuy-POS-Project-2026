import datetime

class POS_System:
    TAX = 0.10
    DISCOUNT_LIMIT = 5000
    DISCOUNT = 0.05
    LOW_STOCK = 5

    def __init__(self):
        self.inventory = {
            "Bread": {"price": 250.00, "stock": 15},
            "Milk": {"price": 320.00, "stock": 4},
            "Eggs": {"price": 600.00, "stock": 20},
            "Sugar": {"price": 150.00, "stock": 50},
            "Flour": {"price": 180.00, "stock": 3},
            "Rice": {"price": 120.00, "stock": 40},
            "Water": {"price": 100.00, "stock": 100},
            "Soap": {"price": 210.00, "stock": 12},
            "Chicken": {"price": 1200.00, "stock": 8},
            "Cooking Oil": {"price": 850.00, "stock": 15}
        }
        self.cart = {}

    def menu(self):
        print("\n--- BEST BUY RETAIL POS ---")
        print("1. Add Item")
        print("2. Remove Item")
        print("3. View Cart")
        print("4. Checkout")
        print("5. Exit")

    def stock_alert(self):
        print("\n[SYSTEM ALERT: LOW STOCK]")
        low = [f"{i} ({d['stock']})" for i, d in self.inventory.items() if d['stock'] < self.LOW_STOCK]
        if low:
            for item in low:
                print(" *", item)
        else:
            print(" All stock levels are healthy.")

    def show_products(self):
        print("\nAvailable Products:")
        for item, data in self.inventory.items():
            print(f"{item} - ${data['price']} (Stock: {data['stock']})")

    def add_item(self):
        self.show_products()
        name = input("\nEnter product name: ").title()

        if name not in self.inventory:
            print("Product not found.")
            return

        try:
            qty = int(input("Enter quantity: "))
            if qty <= 0:
                print("Invalid quantity.")
                return

            if self.inventory[name]["stock"] < qty:
                print("Not enough stock.")
                return

            self.cart[name] = self.cart.get(name, 0) + qty
            self.inventory[name]["stock"] -= qty
            print(f"{qty} {name}(s) added.")

        except:
            print("Invalid input.")

    def remove_item(self):
        if not self.cart:
            print("Cart empty.")
            return

        name = input("Item to remove: ").title()
        if name in self.cart:
            self.inventory[name]["stock"] += self.cart[name]
            del self.cart[name]
            print(f"{name} removed.")
        else:
            print("Item not in cart.")

    def view_cart(self):
        if not self.cart:
            print("\nCart is empty.")
            return 0

        total = 0
        print("\n--- CART ---")
        for item, qty in self.cart.items():
            price = self.inventory[item]["price"]
            cost = price * qty
            total += cost
            print(f"{item:12} x{qty} = ${cost:.2f}")

        print(f"Subtotal: ${total:.2f}")
        return total

    def checkout(self):
        subtotal = self.view_cart()
        if subtotal == 0:
            return

        discount = subtotal * self.DISCOUNT if subtotal > self.DISCOUNT_LIMIT else 0
        taxed = (subtotal - discount) * self.TAX
        total = subtotal - discount + taxed

        print(f"Discount: -${discount:.2f}")
        print(f"Tax: ${taxed:.2f}")
        print(f"TOTAL: ${total:.2f}")

        while True:
            try:
                paid = float(input("Enter payment: $"))
                if paid < total:
                    print("Not enough money.")
                    continue

                change = paid - total
                self.receipt(subtotal, discount, taxed, total, paid, change)
                self.cart.clear()
                break
            except:
                print("Invalid input.")

    def receipt(self, sub, disc, tax, total, paid, change):
        print("\n" + "="*40)
        print("BEST BUY RETAIL STORE")
        print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print("="*40)

        for item, qty in self.cart.items():
            price = self.inventory[item]["price"]
            print(f"{item:12} x{qty} ${price*qty:.2f}")

        print("-"*40)
        print(f"Subtotal: ${sub:.2f}")
        print(f"Discount: -${disc:.2f}")
        print(f"Tax: ${tax:.2f}")
        print(f"Total: ${total:.2f}")
        print(f"Paid: ${paid:.2f}")
        print(f"Change: ${change:.2f}")
        print("="*40)
        print("THANK YOU!\n")

    def run(self):
        while True:
            self.stock_alert()
            self.menu()
            choice = input("Choose option: ")

            if choice == "1":
                self.add_item()
            elif choice == "2":
                self.remove_item()
            elif choice == "3":
                self.view_cart()
            elif choice == "4":
                self.checkout()
            elif choice == "5":
                print("System closed.")
                break
            else:
                print("Invalid choice.")

# Run program
if __name__ == "__main__":
    POS_System().run()
