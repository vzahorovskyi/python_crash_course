sandwich_orders = ["vegie", "pork&cheese", "grilled", "salmon", "bacon&egg"]
finished_sandwiches = []

while sandwich_orders:
    hot_sandwich = sandwich_orders.pop(0)
    print(f"I made your {hot_sandwich}.")
    finished_sandwiches.append(hot_sandwich)
print("--- Finished orders ---")
print(*finished_sandwiches, sep="\n")