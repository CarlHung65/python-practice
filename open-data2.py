import requests
src="https://industry.sports.gov.taipei/opendata/tmsind.json"
response=requests.get(src)
json_data=response.json()
print(type(json_data))
print(json_data[0])
with open("data2.txt", "w", encoding="utf-8") as file:
    for company in json_data:
        file.write(company["CompanyName1"]+"，"+company["Tel"]+"\n")