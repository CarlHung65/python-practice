def make_car(make, type, **info):
    info["make"] = make
    info["type"] = type
    return info

car = make_car("subaru", "outback", color="yellow", tow_package=True)

print(car)