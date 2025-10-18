# Point 實體物件的設計: 平面座標上的點
# class Point:
#     def __init__(self, x, y):
#         self.x=x
#         self.y=y
# p1=Point(1,5)
# print(p1.x, p1.y)
# p2=Point(3,4)
# print(p2.x, p2.y)

# FullName 實體物件的設計: 分開紀錄姓、名資料的全名
class FullName:
    def __init__(self,first,last):
        self.first=first
        self.last=last
n1=FullName("C.W.","Peng")
print(n1.first, n1.last)
n2=FullName("A.B.","Hung")
print(n2.first, n2.last)