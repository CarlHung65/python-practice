# 網路連線
# import urllib.request as request
# src="https://industry.sports.gov.taipei/opendata/tmsind.json"
# with request.urlopen(src) as response:
#     data=response.read().decode("utf-8")  # 取得網站的原始碼 (HTML、CSS、JS) # decode 使用 utf-8 解碼
# print(data)

import urllib.request as request
import json
src="https://industry.sports.gov.taipei/opendata/tmsind.json"
with request.urlopen(src) as response:
    data=json.load(response) # 利用 json 模組處理 json 資料格式
# print(data)

# 取得公司名稱、做成列表
# clist=data["result"]["results"]
# print(clist)
# for company in clist:
#     print(company["公司名稱"])
# 串接、擷取公開資料