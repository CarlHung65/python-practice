from pathlib import Path
import json

"""寫入"""
# nums = input("Your favorite's number is: ")
# path = Path("nums.json")  # 抓檔案給path
# contents = json.dumps(nums)  # 用json.dumps()函式來儲存要寫入的資料
# path.write_text(contents) # path寫入儲存的資料

"""讀取"""
# path = Path("nums.json")  # 抓檔案給path
# contents = path.read_text() # 將path的資料讀取出來給contents
# nums = json.loads(contents) # 用json.loads()函式把contents資料給變數nums
# print(nums)

"""整合"""

def stored_num(path):  
    if path.exists():   # 判斷path是否存在，存在的話將path內的資料撈出並回傳，不存在回傳None
        contents = path.read_text()
        nums = json.loads(contents)
        return nums
    else:
        return None
    
def new_num(path):
    nums = input("Enter your favorite number: ")
    contents = json.dumps(nums)
    path.write_text(contents)
    return nums

def favorite_num():
    path = Path("nums.json")  # 抓取nums.json的路徑給path
    nums = stored_num(path)  # 用stored_num去抓出path內的資料給nums
    if nums:  # 如果nums存在
        print(f"Your favorite number is {nums}")
    else:
        new_num(path)  # 當nums是None時去執行來產生一個新的nums並儲存
        print(f"I'll remember your favorite number {nums}")

favorite_num()