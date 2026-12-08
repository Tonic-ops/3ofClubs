class Menu:
    def __init__(self):
        # self.items is the dictionary that holds the menu items and their prices. 
        # The keys are the item names (strings) and the values are the prices (floats).
        self.items = {
            "Cheeseburger": 5.99,
            "Veggie Burger": 6.49,
            "Chicken Sandwich": 6.99,
            "French Fries": 2.49,
            "Onion Rings": 2.99,
            "Caesar Salad": 4.99,
            "Garden Salad": 4.49,
            "Soda": 1.99,
            "Iced Tea": 1.99,
            "Coffee": 1.49,
            "Milkshake": 3.49,
            "Chocolate Cake": 4.99,
            "Ice Cream Sundae": 3.99,
        }

    def get_items(self) -> dict[str, float]:
        # Returns a copy of the menu items dictionary to prevent external modification.
        return self.items.copy()

    def add_item(self, name: str, price: float) -> None:
        clean_name = name.strip()
        if not clean_name:
            raise ValueError("Item name cannot be empty.")
        if any(existing.lower() == clean_name.lower() for existing in self.items):
            raise ValueError(f"'{clean_name}' is already on the menu.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        
        self.items[clean_name] = round(float(price), 2)

    def update_item(self, name: str, new_price: float) -> None:
        # Check if the item exists in the menu and if the new price is valid. If so, update the price.
        if name not in self.items:
            raise KeyError(f"'{name}' was not found on the menu.")
        if new_price < 0:
            raise ValueError("Price cannot be negative.")

        self.items[name] = round(float(new_price), 2)

    def remove_item(self, name: str) -> None:
        # Check if the item exists in the menu. If it does, remove it; otherwise, raise a KeyError.
        if name not in self.items:
            raise KeyError(f"'{name}' was not found on the menu.")

        del self.items[name]
        # The following line is commented out to prevent the menu from being empty, which could lead to issues in other parts of the application.