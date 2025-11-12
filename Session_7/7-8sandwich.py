sandwich_order = ["tuna sandwich", "chocolate sandwich", "banana sandwich", "pastrami", "pastrami", "pastrami"]
finished_sandwich = []

print("pastrami is sold out")

while "pastrami" in sandwich_order:
    sandwich_order.remove("pastrami")

while sandwich_order:
    current_sandwich = sandwich_order.pop()
    print(f"I made your {current_sandwich}")
    finished_sandwich.append(current_sandwich)

print(finished_sandwich)