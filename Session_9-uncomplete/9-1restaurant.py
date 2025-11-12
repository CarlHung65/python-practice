class Restaurant:
    def __init__(self, name, type):
        self.name = name
        self.type = type
        self.number_served = 0
        self.total_number = 0
    def describe_restaurant(self):
        print(f"The {self.name} is a {self.type} restaurant")
    def open_restaurant(self):
        print(f"The {self.name} is open")
    def set_number_served(self, number):
        self.number_served = number
    def incremet_number_served(self, number):
        self.total_number += number
        print(f"今天總客數:{self.total_number}")

A = Restaurant("書郭義", "火鍋")
B = Restaurant("昭和元", "燒肉")
C = Restaurant("前都", "刷刷鍋")
A.describe_restaurant()
B.describe_restaurant()
C.describe_restaurant()
A.incremet_number_served(10)
A.incremet_number_served(13)