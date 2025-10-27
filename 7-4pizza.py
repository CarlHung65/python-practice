prompt = "請輸入披薩配料名稱(輸入'quit'終止程式): "

active = True

while active:
    message = input(prompt)

    if message == "quit":
        active = False
    
    else:
        print(message)