# break的簡易範例
# n=0
# while n<5:
#     if n==3:
#         break
#     print(n) # 印出迴圈中的 n
#     n+=1
# print(n) # 印出迴圈結束後的 n

# continue的簡易範例
# n=0
# for x in [0,1,2,3]:
#     if x%2==0: # x是偶數
#         continue
#     print(x)
#     n+=1
# print("最後的n ", n)

# # else的簡易範例
# sum=0
# for n in range(11):
#     sum+=n
# else:
#     print(sum) # 印出 1+2+...+10的結果

#綜合範例: 找出整數平方根
n=int(input("輸入一個正整字:"))
for i in range(n):
    if i*i==n:
        print("整數平方根",i)
        break
else:
    print("沒有整數平方根")
