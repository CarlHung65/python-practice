import requests

url = "https://industry.sports.gov.taipei/opendata/tmsind.json"
# 要抓取的網址

response = requests.get(url)
# 發送 GET 請求

json_data = response.json()
# print(json_data)

# clist=json_data["CompanyName1"] # 12-14 錯誤寫法 因為json_data是list 不是 dict
# for company in clist:
#     print(company)

print(type(json_data))  # 查看 json_data 是哪種資料型態
print(json_data[0])   # 查看 json_data的list第一筆資料結構

 with open("data.txt", "w", encoding="utf-8") as file:  #將json_data的公司名稱建立到一個記事本
     for company in json_data:
         file.write(company["CompanyName1"]+"\n")