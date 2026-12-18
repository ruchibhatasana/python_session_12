
import math
import random

kitchen_x = 0
kitchen_y = 0

for order in range(1, 4):

    print("\n===== TIFFIN DELIVERY DESK =====")

    order_id = random.randint(1000, 9999)

    print("Order ID: TF-" + str(order_id))

    x = int(input("Enter customer x coordinate (0-20): "))
    y = int(input("Enter customer y coordinate (0-20): "))

    distance = math.sqrt((x - kitchen_x) ** 2 + (y - kitchen_y) ** 2)
    distance = round(distance, 1)

    if distance <= 5:
        delivery_charge = 0
    else:
        delivery_charge = math.ceil(distance) * 10

    tiffins = int(input("Enter number of tiffins (1-40): "))

    bags = math.ceil(tiffins / 4)
    free_tiffins = math.floor(tiffins / 5)

    paid_tiffins = tiffins - free_tiffins

    food_total = paid_tiffins * 70

    lucky_value = random.random()

    print("Lucky draw value:", round(lucky_value, 2))

    if lucky_value < 0.2:
        discount = 50
        print("₹50 discount applied!")
    else:
        discount = 0
        print("No discount applied.")

    total = food_total + delivery_charge - discount
    total = max(0, total)

    print("\n========== TIFFIN BILL ==========")
    print("Order ID: TF-" + str(order_id))
    print("Delivery distance:", distance, "km")
    print("Total tiffins:", tiffins)
    print("Bags needed:", bags)
    print("Free tiffins:", free_tiffins)
    print("Paid tiffins:", paid_tiffins)
    print("Food amount: ₹", food_total)
    print("Delivery charge: ₹", delivery_charge)
    print("Discount: ₹", discount)
    print("Total amount: ₹", total)
    print("=================================")

print("\nAll 3 orders completed!")
