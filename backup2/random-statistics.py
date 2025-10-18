# 隨機模組
import random

# 隨機選取
# data=random.sample([1,6,8,11,20],3)
# print(data)

# 隨機調換順序
# data=[1,5,8,20]
# random.shuffle(data)
# print(data)

# 隨機取得亂數
# data=random.uniform(60, 100) # 0~1之間的隨機亂數
# print(data)

# 常態分配亂數
# 平均數 100, 標準差 10, 得到的資料多數在 90 ~ 110 之間
# data=random.normalvariate(100, 10)
# print(data)



# 統計模組
import statistics as stat
data=stat.stdev([1,6,4,8,10])
print(data)