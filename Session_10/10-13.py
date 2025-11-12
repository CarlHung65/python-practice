from pathlib import Path
import json

def get_stored_username(path):
    """取得已儲存的使用者名稱"""
    if path.exists():
        contents = path.read_text()
        user_info = json.loads(contents)
        return user_info
    else:
        return None
    
def get_new_username(path):
    """提示新使用者"""
    username = input("What's your name? ")
    age = input("How old are you? ")
    city = input("Where do you live? ")
    user_info ={
    "name" : username,
    "age" : age,
    "city" : city,
    }
    contents = json.dumps(user_info)
    path.write_text(contents)
    return user_info

def greet_user():
    """問候使用者"""
    path = Path("user_info.json")
    user_info = get_stored_username(path)
    if user_info:
        print(f"Welcome back {user_info["name"].title()}!")
        print(f"you are {user_info["age"]} years old,")
        print(f"and live in {user_info["city"]}.")
    else:
        user_info = get_new_username(path)
        print(f"We'll remember you when you come back, {user_info['name'].title()}!")

greet_user()