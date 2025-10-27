prompt = "請輸入年齡: "

active = True

while active:
    age = input(prompt)
    if age == "quit":
        active = False
    else:
        age = int(age)
        if age < 3:
            print("免費")

        elif age >=3 and age <=12:
            print("15元")

        elif age > 12:
            print("20元")

        elif age == "quit":
            active = False