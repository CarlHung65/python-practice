current_users=["Ash", "John", "Mike", "Shen", "Zed"]
new_users=["ash", "Push", "john", "Tom", "roger"]
current_users_lower=[user.lower() for user in current_users] # 先把已存在的使用者都變成小寫

for new_user in new_users: # 將新使用者全部抓出來比較
    if new_user.lower() in current_users_lower: # 每個新使用者都去比對有沒有在已存在的使用者內
        print("使用者已存在")
    else:
        print("帳號未被使用")