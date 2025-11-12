print("If you could visit one place in the world, where would you go?")

active = True
places = {}

while active:
    name = input("What's your name? ")
    place = input("Where would you want to go? ")

    places[name] = place

    active = input("You want add another person's favorite places?(yes/no) ")
    if active == "no":
        active = False

for name,place in places.items():
    print(f"{name} want go to {place}")