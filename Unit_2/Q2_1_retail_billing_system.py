# Name    : Divyansh Sahariya
# Roll No : RU-25-10485
# Unit    : 2 - Python Collections, Modules & Functions
# Question: 2.1 - Modular Retail Inventory & Billing System
#
# Uses the custom module billing_utils.py (same folder)

import billing_utils as bu
from datetime import date


def main():
    inventory = bu.load_inventory()      # nested dictionary
    cart = []                            # list of [code, qty]

    print("Welcome to D.S. General Store -", date.today().strftime("%d %b %Y"))
    customer = input("Customer name: ").strip() or "Walk-in Customer"

    while True:
        print("\n1. Show inventory")
        print("2. Add item to cart")
        print("3. View cart")
        print("4. Generate invoice and exit")
        print("5. Exit without buying")
        choice = input("Choice: ").strip()

        if choice == "1":
            bu.show_inventory(inventory)

        elif choice == "2":
            code = input("Product code: ").strip().upper()
            try:
                qty = int(input("Quantity: "))
            except ValueError:
                print("Quantity should be a number.")
                continue
            print(bu.add_to_cart(inventory, cart, code, qty))

        elif choice == "3":
            if not cart:
                print("Cart is empty.")
                continue
            for code, qty in cart:
                print(f"  {inventory[code]['name']} x {qty}")
            print(f"  Subtotal: Rs {bu.subtotal(inventory, cart):.2f}")
            print("  Unique categories:", bu.bought_categories(cart))

        elif choice == "4":
            if not cart:
                print("Add something to the cart first.")
                continue
            bu.print_invoice(inventory, cart, customer)
            break

        elif choice == "5":
            print("Bye!")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
