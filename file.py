# 儲存檔案
# file=open("data.txt", mode="w", encoding="utf-8") # 開啟 # 直接輸入檔名會在目前資料夾中建立檔案 # 需要中文要指定開啟檔案的編碼  
# file.write("Hello file\nsecond line\n中文測試") # 操作
# file.close() # 關閉

# with open("data.txt", mode="w", encoding="utf-8") as file:  # 最佳實務 不須close
#      file.write("5\n6\n3\n7")

# 讀取檔案
# 把檔案中的數字資料，一行一行的讀取出來，並計算總合

# sum=0
# with open("data.txt", mode="r", encoding="utf-8") as file:
#     for line in file:   # 一行一行讀取
#         sum+=int(line)   # 將字串轉換為整數並累加
# print(sum)

# 使用 JSON 格式讀取、複寫檔案
import json
# 從檔案中讀取資料,放入變數 data 裡面
with open("config.json", mode="r") as file:
    data=json.load(file)
print(data)  # data 是一個字典資料
data["name"]="New name"  # 修改變數中的資料
# 將新資料複寫回檔案中
with open("config.json", mode="w") as file:
    json.dump(data, file)


# print("name:", data["name"])
# print("version:", data["Version"])