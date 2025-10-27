guest=["Pig", "Elephant", "Cat"] # 客人清單有3人
for i in guest:
    print(f"親愛的{i},邀請你來吃飯")

no_come="Elephant"  # 大象不能來
guest.remove(no_come) 
print(f"{no_come}無法到來，另外邀請Dog") # 印出大象不能來
guest.append("Dog") # 找狗來
for i in guest:
    print(f"親愛的{i},邀請你來吃飯") #邀請剩下的動物

guest.insert(0,"Rat")
guest.insert(1,"Rabbit")
guest.append("Bear")
print("臨時新增座位")  # 找3個新的動物來吃
for i in guest:
    print(f"親愛的{i},邀請你來吃飯")

print("只能邀請兩位") # 結果只有2個位置
print(guest)
for i in range(4):
    print(f"很抱歉{guest.pop()},不能與你共餐")

for i in guest:
    print(f"親愛的{i},邀請你來吃飯")

for i in range(2): # 把大家都趕出去
    del guest[0]

print(guest)