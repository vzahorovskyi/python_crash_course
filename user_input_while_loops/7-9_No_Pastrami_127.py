sandwich_orders = ["vegie", "pastrami", "grilled", "pastrami", "salmon", 
                   "pastrami",
                   ]
finished_sandwiches = []
print("Sorry, we ran out of pastrami")
while "pastrami" in sandwich_orders:
    sandwich_orders.remove('pastrami')
while sandwich_orders:
    hot_sand = sandwich_orders.pop(0)
    finished_sandwiches.append(hot_sand)
print("\n--- Order is ready ---")
for sandwich in finished_sandwiches:
    print(sandwich.title())

