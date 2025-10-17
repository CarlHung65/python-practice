# 定義函式
# def multiply(n1,n2):
#     x=n1*n2
#     return x
# # 呼叫函式
# value=multiply(3,4)
# print(value)
# value=multiply(5,5)
# print(value)

# 函式可用來做程式的包裝:同樣邏輯重複利用
def calculate(max):
    sum=0
    for n in range(1,max+1):
        sum+=n
    print(sum)

calculate(10)
calculate(20)