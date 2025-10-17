#參數的預設資料
# def power(base,exp=0):
#     print(base**exp)
# power(3,2)
# power(4)
#使用參數名稱對應
# def divide(n1,n2):
#     print(n1/n2)
# divide(2,4)
# divide(n2=2,n1=4)
#無限參數資料
def avg(*ns):   #計算平均值
    sum=0
    for n in ns:
        sum+=n
    print(sum/len(ns))
avg(3,4)
avg(1,7,13)
avg(-5,12,-1)