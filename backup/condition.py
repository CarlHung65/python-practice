# 判斷式
#x=input("請輸入數字: ") #input 取得使用者輸入資料，字串型態的資料
#x=int(x) #將X轉換成數字型態 可將2.3行合併寫成 n=int(input("請輸入數字: "))
#if x > 200:
#    print("True一 執行,大於200")
#elif x > 100:
#    print("True二 執行,大於100、小於等於200")
#else:
#    print("False 執行,小於等於100")
#四則運算
n1=int(input("請輸入數字一: "))
n2=int(input("請輸入數字二: "))
op=input("請輸入+,-,*,/")
if op == "+" :
    print(n1+n2)
elif op == "-" :
    print(n1-n2)
elif op == "*" :
    print(n1*n2)
elif op == "/" :
    print(n1/n2)
else:
    print("不支援的運算")