people={
    "0":{
        "first_name" : "Hung",
        "last_name" : "Carl",
        "age"  : 26,
        "city" : "New Taipei",
    },
    "1":{
        "first_name" : "Lin",
        "last_name" : "Jack",
        "age"  : 10,
        "city" : "Taipei",
    },
}
for k,v in people.items():
    print(f"User Number:{k}")
    print(f"Full name:{v["first_name"]} {v["last_name"]}")
    print(f"Location:{v["city"]}")
    print(f"Age:{v["age"]}")
    

# favorite_number={}
# favorite_number["a"] = 6
# favorite_number["b"] = 10
# favorite_number["c"] = 17
# print(favorite_number)

# glossary={}
# glossary["string"] = "任意文字內容"
# glossary["number"] = "整數、長整數、浮點數"
# glossary["list"] = "有順序、可變動的資料集合。例如成績"
# glossary["tuple"] = "有順序、不可變動的資料集合"
# glossary["Dictionary"] = "鑑值對(Key-Value Pair)的集合。資料庫用"
# for k,v in glossary.items():
#     print(f"\n{k}:{v}")