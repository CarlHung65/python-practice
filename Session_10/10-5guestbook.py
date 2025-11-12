from pathlib import Path

path = Path("guest_book.txt")

active = True
book = ""

while active:
    name = input("Enter your name.If you want to end, Enter 'No'. ")
    if name == "No" or name == "no" or name == "NO" :
        active = False
    else:
        book += f"{name}\n"

path.write_text(book)