pizza = {
    "crust" : "thick",
    "topping" : ["mushrooms", "extra cheese"],
}
print(f"You order a {pizza['crust']}-crust pizza with the following topping:")

for topping in pizza["topping"]:
    print(f"{topping}")