# 計算BMI
def BMI(x, y):
    n=x/((y/100)*(y/100))
    print(n)
# 計算攝氏轉華氏
def Temperature(f):
    c=(9/5)*f+32
    print(c)
BMI(50,180)
Temperature(30)