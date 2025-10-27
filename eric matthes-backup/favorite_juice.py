juice=["orange", "watermelon", "guva"]
for saste in juice:
    print(f"I like {saste} juice")
print("I really like juice!")


animals=["Cat", "Dog", "Bear", "Bird", "Tiger", "Coala"]
for animal in animals:
    print(f"{animal} so cute")
print("These animals really so cute!")

for animal in animals[:3]:
    print(f"My first three animals in the list are:{animal}")

new_animals=animals[:]

animals.append("Pig")
new_animals.append("Rat")

for animal in animals:
    print(f"My favorite's animals are:{animal}")

for animal in new_animals:
    print(f"New naimal lists are:{animal}")