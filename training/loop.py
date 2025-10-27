# 9x9 乘法表
# for x in range(1,10):
#     for y in range(1,10):
#         print(x, "*", y, "=", x*y)

# 費氏數列  自己寫的
# x=0
# y=1
# sum=0
# for count in range(20):
#     print(sum)
#     sum=x+y
#     x=y
#     y=sum

# # 費氏數列 網路上的解法
# def fibonacci_iterative(n):
#     if n <= 1:
#         return n
#     a, b = 0, 1
#     for _ in range(n - 1):
#         a, b = b, a + b
#     return b

# # 範例
# print(fibonacci_iterative(6)) # 輸出: 8

# 猜數字遊戲
import random
n=int(random.uniform(0,10))  # int 把亂數(有小數點)變成整數
for count in range(3):  # count 0,1,2
    x=int(input("輸入數字1~10:"))
    if count < 2:
        if x == n:
            print("猜對了")
            break
        elif x > n:
            print("猜錯了，往小一點的數字猜")
        elif x < n:
            print("猜錯了，往大一點的數字猜")
    elif count == 2:
        if x == n:
            print("猜對了")
            break
        else:
            print("猜錯了，公布答案:", n)