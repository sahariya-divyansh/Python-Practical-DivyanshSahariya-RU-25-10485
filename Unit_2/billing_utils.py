# Name    : Divyansh Sahariya
# Roll No : RU-25-10485
# Unit    : 2 - Python Collections, Modules & Functions
# Question: 2.1 - helper module for the Retail Inventory & Billing System

import math
from datetime import datetime

GST_RATE = 0.18

# category of every product code, used for the set operations
CATEGORY = {
    "P101": "Stationery",
    "P102": "Stationery",
    "P103": "Electronics",
    "P104": "Electronics",
    "P105": "Grocery",
    "P106": "Grocery",
    "P107": "Personal Care",
}

PROMO_CATEGORIES = {"Electronics", "Personal Care"}


def load_inventory():
    return {
        "P101": {"name": "Notebook (200 pg)", "price": 60.0, "stock": 50},
        "P102": {"name": "Gel Pen (pack of 5)", "price": 45.0, "stock": 80},
        "P103": {"name": "USB Cable", "price": 249.0, "stock": 15},
        "P104": {"name": "Earphones", "price": 599.0, "stock": 10},
        "P105": {"name": "Basmati Rice 1kg", "price": 120.0, "stock": 30},
        "P106": {"name": "Green Tea (25 bags)", "price": 155.0, "stock": 20},
        "P107": {"name": "Face Wash", "price": 199.0, "stock": 25},
    }


def show_inventory(inventory):
    print(f"\n{'Code':<6}{'Product':<22}{'Category':<15}{'Price':>8}{'Stock':>7}")
    print("-" * 58)
    for code, item in inventory.items():
        print(f"{code:<6}{item['name']:<22}{CATEGORY[code]:<15}{item['price']:>8.2f}{item['stock']:>7}")


def add_to_cart(inventory, cart, code, qty):
    if code not in inventory:
        return "Invalid product code."
    if qty <= 0:
        return "Quantity must be positive."
    if qty > inventory[code]["stock"]:
        return f"Only {inventory[code]['stock']} left in stock."
    inventory[code]["stock"] -= qty
    # if the item is already in cart, just increase quantity
    for entry in cart:
        if entry[0] == code:
            entry[1] += qty
            return "Quantity updated in cart."
    cart.append([code, qty])
    return "Added to cart."


def subtotal(inventory, cart):
    return sum(inventory[c]["price"] * q for c, q in cart)


def discount_rate(amount):
    # tiered discount
    if amount >= 2000:
        return 0.10
    elif amount >= 1000:
        return 0.05
    return 0.0


def bought_categories(cart):
    return {CATEGORY[code] for code, _ in cart}


def promo_report(cart):
    bought = bought_categories(cart)
    return {
        "bought": bought,
        "promo_used": bought & PROMO_CATEGORIES,        # intersection
        "promo_missed": PROMO_CATEGORIES - bought,      # difference
        "all": bought | PROMO_CATEGORIES,               # union
    }


def print_invoice(inventory, cart, customer):
    now = datetime.now()
    print("\n" + "=" * 52)
    print("               D.S. GENERAL STORE")
    print("=" * 52)
    print(f"Invoice No : INV{now.strftime('%Y%m%d%H%M%S')}")
    print(f"Date/Time  : {now.strftime('%d-%m-%Y %I:%M %p')}")
    print(f"Customer   : {customer}")
    print("-" * 52)
    print(f"{'Item':<22}{'Qty':>5}{'Rate':>10}{'Amount':>12}")
    print("-" * 52)
    for code, qty in cart:
        item = inventory[code]
        print(f"{item['name']:<22}{qty:>5}{item['price']:>10.2f}{item['price'] * qty:>12.2f}")
    print("-" * 52)

    sub = subtotal(inventory, cart)
    disc_rate = discount_rate(sub)
    disc = sub * disc_rate
    after_disc = sub - disc
    gst = after_disc * GST_RATE
    grand = after_disc + gst
    rounded = math.ceil(grand)       # round up to the next rupee

    print(f"{'Subtotal':<39}{sub:>12.2f}")
    print(f"{'Discount (' + str(int(disc_rate * 100)) + '%)':<39}{-disc:>12.2f}")
    print(f"{'GST (18%)':<39}{gst:>12.2f}")
    print(f"{'Grand Total':<39}{grand:>12.2f}")
    print(f"{'Round off':<39}{rounded - grand:>12.2f}")
    print(f"{'NET PAYABLE':<39}{rounded:>12.2f}")
    print("=" * 52)

    promo = promo_report(cart)
    print("Categories purchased :", ", ".join(sorted(promo["bought"])))
    if promo["promo_used"]:
        print("Promo categories used:", ", ".join(sorted(promo["promo_used"])))
    if promo["promo_missed"]:
        print("Don't miss our offers on:", ", ".join(sorted(promo["promo_missed"])))
    print("         Thank you! Visit again :)")
    print("=" * 52)
