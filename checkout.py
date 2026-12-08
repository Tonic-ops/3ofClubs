class Checkout:
    def __init__(self, tax_rate: float = 0.07):
        # Set the sales tax rate.
        self.tax_rate = tax_rate

    def calculate_subtotal(self, order) -> float:
        # Retrieve the subtotal from the Order class.
        return order.get_subtotal()

    def calculate_tax(self, order) -> float:
        # Calculate the sales tax.
        return round(self.calculate_subtotal(order) * self.tax_rate, 2)

    def calculate_total(self, order) -> float:
        # Calculate the final total including tax.
        return round(
            self.calculate_subtotal(order) + self.calculate_tax(order), 2
        )

    def generate_receipt(self, order) -> str:
        # Make sure the order is not empty.
        if not order.get_items():
            raise ValueError("Cannot checkout with an empty order.")

        # Create an itemized receipt.
        receipt = "RESTAURANT ORDER RECEIPT\n"
        receipt += "-" * 35 + "\n"

        for name, details in order.get_items().items():
            quantity = details["quantity"]
            price = details["price"]
            item_total = quantity * price

            receipt += f"{name} x{quantity}: ${item_total:.2f}\n"

        receipt += "-" * 35 + "\n"
        receipt += f"Subtotal: ${self.calculate_subtotal(order):.2f}\n"
        receipt += f"Tax: ${self.calculate_tax(order):.2f}\n"
        receipt += f"Total: ${self.calculate_total(order):.2f}\n"
        receipt += "\nThank you for your order!"

        return receipt

    def complete_order(self, order) -> str:
        # Generate the receipt before clearing the order.
        receipt = self.generate_receipt(order)

        # Clear the order for the next customer.
        order.clear_order()

        return receipt