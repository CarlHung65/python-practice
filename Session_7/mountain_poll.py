responses = {}

polling_active = True

while polling_active:
    name = input("What's your name? ")
    response = input("Which mountain would you like to climb someday? ")

    responses[name] = response

    repeat = input("Do you want to another person repspnd?(yes/no) ")

    if repeat == "no":
        polling_active = False

for name,mountain in responses.items():
    print(f"{name.title()} likes mountain is {mountain.title()}")