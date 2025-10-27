favorite_languages={}
favorite_languages["Chloe"] = "Python"
favorite_languages["Emma"] = "C#"
favorite_languages["Myers"] = "Java"

friends=["Emma", "Myers", "9QOQ"]

for key,value in favorite_languages.items():
    print(f"\nHi {key}.")

    if key in friends:
        print(f"I like {value} too!")

for name in friends:
    if name not in favorite_languages.keys():
        print(f"\nHey {name},I hope you can accept my poll!")