cities = {
    "Paris":{
        "country" : "France",
        "population" : "14.6M",
        "fact" : "在第一次和第二次世界大戰期間，巴黎雖然沒有受到嚴重破壞，但在二戰期間曾被德軍佔領"   
    },
    "New York":{
        "country" : "America",
        "population" : "8.4M",
        "fact" : "紐約市所在的區域是美國獨立戰爭早期重要戰役的發生地",
    },
    "London":{
        "country" : "United Kingdom",
        "population" : "9.1M",
        "fact" : "建設世界第一條地鐵、公共汽車和鐵路線，重塑了城市的面貌和交通",
    },
}
for city,info in cities.items():
    print(city)
    print(f"Country:{info["country"]}")
    print(f"population:{info["population"]}")
    print(f"fact:{info["fact"]}")