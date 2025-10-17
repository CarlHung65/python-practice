#集合(set)的運算
s1={3,4,5}
print(3 in s1)
s2={4,5,6,7}
s3=s1&s2 #交集:取兩個集合中相同的資料
print(s3)
s4=s1|s2 #聯集:取兩個集合中的所有資料，但不重複取
print(s4)
s5=s1-s2 #差集:從S1中，減去S2重疊的資料
print(s5)
s6=s1^s2 #反交集:取兩個集合中，不重疊的資料
print(s6)
s=set("Hello") #把字串中的字母拆解成集合
print(s)
print("----------------------------------")
#字典(dictionary)的運算
dic={"Apple":"蘋果","Key":"鑰匙"}
print(dic["Apple"])
dic["Apple"]="小蘋果"
print(dic["Apple"])
print("Apple" in dic) #判斷 key 是否存在
print("蘋果" in dic) #判斷是依照 key 不是 Value
print(dic)
del dic["Apple"] #刪除字典中的鑑值對
print(dic)
print("----------------------------------")
dic1={x:x*2 for x in [3,4,5]} #從列表的資料當成基礎，來產生字典
print(dic1)