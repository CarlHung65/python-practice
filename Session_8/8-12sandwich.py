def make_sandwich(*toppings):
    print("Your sandwich with following toppings:")
    for topping in toppings:
        print(topping)

make_sandwich("chocolate", "banana", "apple")