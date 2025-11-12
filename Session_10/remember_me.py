from pathlib import Path
import json

def get_stored_username(path):
    """取得已儲存的使用者名稱"""
    if path.exists():
        contents = path.read_text()
        username = json.loads(contents)
        return username
    else:
        return None
    
def get_new_username(path):
    """提示新使用者"""
    username = input("What's your name? ")
    contents = json.dumps(username)
    path.write_text(contents)
    return username

def greet_user():
    """問候使用者"""
    path = Path("username.json")
    username = get_stored_username(path)
    if username:
        print(f"Welcome back {username.title()}!")
    else:
        username = get_new_username(path)
        print(f"We'll remember you when you come back, {username.title()}!")

greet_user()