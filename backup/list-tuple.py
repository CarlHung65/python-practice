#有序可變動列表 List
grades=[20,50,45,80,90]
print(grades)
grades[0]=27  #把27放入List的第一個位置
print(grades)
grades[1:4]=[]  #將列表中編號1-3中的資料變成空值
print(grades)
print(grades[1])
grades+=[15,88]   #新增列表內資料
print(grades)
length=len(grades)  #取得列表長度
print(length)
print("--------------------------------------")
data=[[1,2,3],[4,5,6]]
print(data)
data[0][0:2]=[5,5,5]
print(data)
print("--------------------------------------")
#有序不可變動列表 Tuple
x=(3,4,5)
print(x[0:2])
