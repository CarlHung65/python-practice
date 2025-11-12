# def show_message(messages):
#     for message in messages:
#         print(message)
# msg = ["ABC", "BBB", "CHG"]
# show_message(msg)


def send_messages(msgs,complete_msgs):
    while msgs:
        cur_msg = msgs.pop()
        print(f"Message is {cur_msg}")
        complete_msgs.append(cur_msg)

def show_message(complete_msgs):
    for msg in complete_msgs:
        print(msg)

A = ["QQ", "GG", "JJ"]
B = []

send_messages(A,B)
show_message(B)