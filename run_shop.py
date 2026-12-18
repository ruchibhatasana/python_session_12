from hardware_shop import stock
from hardware_shop import pricing

inventory = {}

stock.add_item(inventory, "Hammer", 10, 250)
stock.add_item(inventory, "Screwdriver", 3, 120)
stock.add_item(inventory, "Drill Machine", 2, 1500)
stock.add_item(inventory, "Paint Brush", 5, 80)
stock.add_item(inventory, "Wrench", 8, 300)
stock.add_item(inventory, "Nails", 4, 50)

cart = {
    "Hammer": 2,
    "Screwdriver": 1,
    "Nails": 3
}

total = pricing.cart_total(inventory, cart)

print("Total amount including GST: ₹", total)