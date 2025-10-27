users=["admin", "apple1", "banana2", "monkey1", "dogdog"]
if users:
    for user in users:
        if user == "admin":
            message = f"Hello {user},would you like to see a status report?"
            print(message)
        else:
            message = f"Hello {user},thank you for logging in again."
            print(message)
else:
    message = "We need to find some users!"
    print(message)