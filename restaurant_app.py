

import tkinter as tk
from tkinter import ttk, messagebox

from menu import Menu
from order import Order
from checkout import Checkout


class RestaurantApp:
    def __init__(self, root):
        self.root = root

        # The three attributes from the UML diagram.
        self.menu = Menu()
        self.order = Order(self.menu)
        self.checkout = Checkout()

        # Build the three areas of the window, left to right.
        self.build_menu_panel()
        self.build_order_panel()
        self.build_totals_panel()

        # Fill the menu list as soon as the window opens.
        self.display_menu()

   