# main.py


import tkinter as tk                      
from restaurant_app import RestaurantApp 


def main():
    root = tk.Tk()                              
    root.title("Restaurant Ordering System")   
    RestaurantApp(root)                         
    root.mainloop()                             



if __name__ == "__main__":
    main()
