# 字典放入串列中使用

Happy = {"name":"Happy", "kinds" : "Dog", "master" : "Jack"}
Kitty = {"name":"Kitty", "kinds" : "Cat", "master" : "Emma"}


pets=[Happy,Kitty]

for pet in pets:
    print(f"Name:{pet["name"]}")
    print(f"Kinds:{pet["kinds"]}")
    print(f"Master Name:{pet["master"]}")