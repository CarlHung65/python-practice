prompt = "\nTell me something, and I will repeat it back to you"
prompt += "\nEnter 'quit' to end to program. "

active = True  # 建立一個flag變數，用來決定程式是否執行。在複雜程式中，加入elif條件來停止程式

while active:
    message = input(prompt)

    if message == "quit":
        active = False
    else:
        print(message)