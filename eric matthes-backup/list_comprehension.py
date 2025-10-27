# squares = []
# for value in range(1,11):
#     square = value ** 2
#     squares.append(square)
# print(squares)


# # 串列推導式

# squares_list=[value**2 for value in range(1,11)]
# print(squares_list)

# 串列 1~1000
# squares=[]
# for number in range(1,1001):
#     squares.append(number)
# print(min(squares))
# print(max(squares))
# print(sum(squares))

# 使用range()建立1~20的奇數串列
# rg=[]
# for number in range(1,20,2):
#     rg.append(number)
#     print(rg)

# 建立3~30之間是3的倍數的串列
# rg=[]
# for number in range(3,31,3):
#     rg.append(number)
#     print(rg)

# 印出1~10的3次方
# rg=[]
# for number in range(1,11):
#     square = number**3
#     rg.append(square)
# print(rg)

squares=[number**3 for number in range(1,11)]
print(squares)