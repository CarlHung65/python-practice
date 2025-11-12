class User:
    def __init__(self, first, last, *info):
        self.first = first
        self.last = last
        self.info = info
        self.login_attempts = 0

    def describe_user(self):
        print(f"\n{self.first.title()} {self.last.title()}'s info:")
        if not self.info:                                              # 如果info沒有傳入值
                print("No info")
        for info in self.info:
            if info is None or info == "":
                print("No info")
            else:
                print(info)
    
    def greet_user(self):
        print(f"\nHello {self.first.title()} {self.last.title()}")

    def increment_login_attempts(self):
         self.login_attempts += 1
    
    def reset_login_attempts(self):
         self.login_attempts = 0

A = User("Carl", "Hung", "Handsome", "Smart")
B = User("Emma", "Myers", "Cute")
C = User("Big", "Mom")

A.increment_login_attempts()
print(A.login_attempts)
A.increment_login_attempts()
print(A.login_attempts)
A.reset_login_attempts()
print(A.login_attempts)