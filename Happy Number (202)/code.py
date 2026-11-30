class Solution:
    # Method - 1
    # def checking(self, a):
    #     global seen
    #     ans = 0
    #     while a != 0:
    #         temp = a % 10
    #         a = int(a/10)
    #         ans += temp**2
    #     if ans == 1:
    #         return True
    #     if ans in seen:
    #         return False
    #     else:
    #         seen.add(ans)
    #         if self.checking(ans):
    #             return True
    #         else:
    #             return False
    # def isHappy(self, n: int) -> bool:
    #     global seen
    #     if n == 1:
    #         return True
    #     seen = {n}
    #     return self.checking(n)
    #_______________________________________
    # Method - 2
    # def checking(self, a):
    #     global seen
    #     ans = 0
    #     while a != 0:
    #         temp = a % 10
    #         a = a//10
    #         ans += temp**2
    #     if ans == 1:
    #         return True
    #     if ans in seen:
    #         return False
    #     else:
    #         seen.add(ans)
    #         if self.checking(ans):
    #             return True
    #         else:
    #             return False
    # def isHappy(self, n: int) -> bool:
    #     global seen
    #     if n == 1:
    #         return True
    #     seen = {n}
    #     return self.checking(n)
    # ___________________________________
    # Method - 3
    # def checking(self, a, seen):
    #     ans = 0
    #     while a != 0:
    #         temp = a % 10
    #         a = a//10
    #         ans += temp**2
    #     if ans == 1:
    #         return True
    #     if ans in seen:
    #         return False
    #     else:
    #         seen.add(ans)
    #         if self.checking(ans, seen):
    #             return True
    #         else:
    #             return False
    # def isHappy(self, n: int) -> bool:
    #     if n == 1:
    #         return True
    #     seen = {n}
    #     return self.checking(n, seen)
    # _______________________________________
    # Method - 4
    # def checking(self, a, seen):
    #     ans = 0
    #     while a != 0:
    #         temp = a % 10
    #         a = a//10
    #         ans += temp**2
    #     if ans == 1:
    #         return True
    #     if ans in seen:
    #         return False
    #     else:
    #         seen.add(ans)
    #         return self.checking(ans, seen)
    # def isHappy(self, n: int) -> bool:
    #     if n == 1:
    #         return True
    #     seen = {n}
    #     return self.checking(n, seen)
    # ______________________________________________
    # Method - 5
    # def checking(self, a, seen):
    #     ans = 0
    #     while a != 0:
    #         temp = a % 10
    #         a = a//10
    #         ans += temp**2
    #     if ans == 1:
    #         return True
    #     if ans in seen:
    #         return False
    #     else:
    #         seen.add(ans)
    #         return self.checking(ans, seen)
    # def isHappy(self, n: int) -> bool:
    #     seen = set()
    #     return self.checking(n, seen)
    # _____________________________________________
    # Method - 6
    def checking(self, a, seen):
        ans = 0
        while a != 0:
            temp = a % 10
            a = a//10
            ans += temp**2
        if ans == 1:
            return True
        elif ans in seen:
            return False
        seen.add(ans)
        return self.checking(ans, seen)
    def isHappy(self, n: int) -> bool:
        seen = set()
        return self.checking(n, seen)
