# 字典中的value是串列
favorite_places = {
    "jack":["american","japan"],
    "emma":["taiwan"],
    "kobe":["vienam","taiwan"],
}

for name,places in favorite_places.items():
    if len(places) == 1:
        print(f"\n{name.title()} favorite's country is:")
        for place in places:
            print(place)
    else:
        print(f"\n{name.title()} favorite's country are:")
        for place in places:
            print(place)