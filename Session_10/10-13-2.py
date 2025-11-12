from pathlib import Path
import json

username = input("What's your name? ")
age = input("How old are you? ")
city = input("Where do you live? ")

user_info ={
    "name" : username,
    "age" : age,
    "city" : city,
    }

path = Path("user_info.json")
contents = json.dumps(user_info)
path.write_text(contents)


contents = path.read_text()
info = json.loads(contents)

print(f"Wellcome back {info["name"]}, you are {info["age"]} years old, and live in {info["city"]}")