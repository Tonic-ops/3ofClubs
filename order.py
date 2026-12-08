from menu import Menu


class Order:
    def __init__(self, menu: Menu):
        # Connect the order to the restaurant menu.
        self.menu = menu
        self.items = {}

    def add_item(self, name: str, quantity: int = 1) -> None:
        # Check that the quantity is valid.
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Quantity must be a positive whole number.")

        # Make sure the item exists on the menu.
        menu_items = self.menu.get_items()

        if name not in menu_items:
            raise KeyError(f"'{name}' was not found on the menu.")

        # Add the item or increase its quantity.
        if name in self.items:
            self.items[name]["quantity"] += quantity
        else:
            self.items[name] = {
                "price": menu_items[name],
                "quantity": quantity
            }

    def remove_item(self, name: str) -> None:
        # Remove an item from the order.
        if name not in self.items:
            raise KeyError(f"'{name}' was not found in the order.")

        del self.items[name]

    def update_quantity(self, name: str, quantity: int) -> None:
        # Change the quantity of an existing item.
        if name not in self.items:
            raise KeyError(f"'{name}' was not found in the order.")

        if type(quantity) is not int or quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        if quantity == 0:
            self.remove_item(name)
        else:
            self.items[name]["quantity"] = quantity

    def get_items(self) -> dict:
        # Return a copy of the order.
        return {
            name: details.copy()
            for name, details in self.items.items()
        }

    def get_subtotal(self) -> float:
        # Calculate the subtotal before tax.
        subtotal = 0.0

        for details in self.items.values():
            subtotal += details["price"] * details["quantity"]

        return round(subtotal, 2)

    def clear_order(self) -> None:
        # Clear all items from the order.
        self.items.clear()


if __name__ == "__main__":
    menu = Menu()
    order = Order(menu)

    order.add_item("Cheeseburger", 2)
    order.add_item("French Fries", 1)
    order.add_item("Soda", 2)

    print("Current Order:")
    for name, details in order.get_items().items():
        print(f"{name}: {details['quantity']} x ${details['price']:.2f}")

    print(f"\nSubtotal: ${order.get_subtotal():.2f}")

    order.update_quantity("Cheeseburger", 3)
    print(f"Updated Subtotal: ${order.get_subtotal():.2f}")

    order.remove_item("Soda")
    print(f"Subtotal after removing Soda: ${order.get_subtotal():.2f}")