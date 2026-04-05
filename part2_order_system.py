menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

#TASK1
categories = ["Starters", "Mains", "Desserts"]

for cat in categories:
    print(f"===== {cat} =====")
    for item, details in menu.items():
        if details["category"] == cat:
            availability = "Available" if details["available"] else "Unavailable"
            print(f"{item:<18} ₹{details['price']:<8.2f} [{availability}]")

total_items = len(menu)
available_items = sum(1 for item in menu.values() if item["available"])
most_expensive = max(menu.items(), key=lambda x: x[1]["price"])
under_150 = {name: details["price"] for name, details in menu.items() if details["price"] < 150}

print("\n--- Menu Statistics ---")
print(f"Total items on menu: {total_items}")
print(f"Total available items: {available_items}")
print(f"Most expensive item: {most_expensive[0]} (₹{most_expensive[1]['price']})")
print(f"Items under ₹150: {', '.join([f'{k} (₹{v})' for k, v in under_150.items()])}")

#TASK2

cart = []

def add_to_cart(item_name, qty):
    if item_name not in menu:
        print(f"Error: '{item_name}' does not exist in the menu.")
        return
    if not menu[item_name]["available"]:
        print(f"Error: '{item_name}' is currently unavailable.")
        return
    
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] += qty
            return
    
    
    cart.append({"item": item_name, "quantity": qty, "price": menu[item_name]["price"]})

def remove_from_cart(item_name):
    global cart
    initial_len = len(cart)
    cart = [item for item in cart if item["item"] != item_name]
    if len(cart) == initial_len:
        print(f"Error: {item_name} not found in cart.")

print("\n--- Simulating Cart Operations ---")
add_to_cart("Paneer Tikka", 2)
add_to_cart("Gulab Jamun", 1)
add_to_cart("Paneer Tikka", 1) 
add_to_cart("Mystery Burger", 1)
add_to_cart("Chicken Wings", 1)
remove_from_cart("Gulab Jamun")

print("\n========== Order Summary ==========")
subtotal = 0
for entry in cart:
    line_total = entry["quantity"] * entry["price"]
    subtotal += line_total
    print(f"{entry['item']:<18} x{entry['quantity']}    ₹{line_total:>8.2f}")

gst = subtotal * 0.05
total_payable = subtotal + gst

print("-" * 36)
print(f"{'Subtotal:':<24} ₹{subtotal:>8.2f}")
print(f"{'GST (5%):':<24} ₹{gst:>8.2f}")
print(f"{'Total Payable:':<24} ₹{total_payable:>8.2f}")
print("=" * 36)

#TASK3

import copy
#1 Deep copy and verification 
inventory_backup = copy.deepcopy(inventory)
inventory["Paneer Tikka"]["stock"] = 999 

print("\n--- Deep Copy Verification ---")
print(f"Modified Inventory (Paneer): {inventory['Paneer Tikka']['stock']}")
print(f"Backup Inventory (Paneer): {inventory_backup['Paneer Tikka']['stock']}")

# Restore to original
inventory = copy.deepcopy(inventory_backup)

# 2. Simulate Order Fulfillment (from Task 2 cart)
print("\n--- Processing Inventory Deductions ---")
for entry in cart:
    item = entry["item"]
    requested = entry["quantity"]
    
    if item in inventory:
        current_stock = inventory[item]["stock"]
        if current_stock < requested:
            print(f"Warning: Insufficient stock for {item}. Deducting remaining {current_stock}.")
            inventory[item]["stock"] = 0
        else:
            inventory[item]["stock"] -= requested

# 3. Reorder Alerts
for item, data in inventory.items():
    if data["stock"] <= data["reorder_level"]:
        print(f"Reorder Alert: {item} — Only {data['stock']} unit(s) left (reorder level: {data['reorder_level']})")

#TASK4
# 1. Add New Data
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"], "total": 260.0},
]

# 2. Daily Revenue and Best Selling Day
daily_revenue = {}
item_counts = {}

for date, orders in sales_log.items():
    revenue = sum(order["total"] for order in orders)
    daily_revenue[date] = revenue
    
    for order in orders:
        for item in order["items"]:
            item_counts[item] = item_counts.get(item, 0) + 1

best_day = max(daily_revenue, key=daily_revenue.get)
most_ordered_item = max(item_counts, key=item_counts.get)

print("\n--- Daily Revenue Report ---")
for date, rev in daily_revenue.items():
    print(f"{date}: ₹{rev:.2f}")

print(f"\nBest-selling day: {best_day} (₹{daily_revenue[best_day]:.2f})")
print(f"Most ordered item: {most_ordered_item} (Ordered {item_counts[most_ordered_item]} times)")

# 3. Numbered list of all orders
print("\n--- Master Order List ---")
all_orders = []
for date, orders in sales_log.items():
    for order in orders:
        all_orders.append((date, order))

for i, (date, order) in enumerate(all_orders, 1):
    items_str = ", ".join(order["items"])
    print(f"{i}. [{date}] Order #{order['order_id']} — ₹{order['total']:.2f} — Items: {items_str}")

    