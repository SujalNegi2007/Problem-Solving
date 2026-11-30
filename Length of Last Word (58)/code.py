class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        # Method - 1
        # return len(s.strip().split(" ")[-1])
        # _______________________________________
        # Method - 2
        # ans = ""
        # for i in range(len(s)-1,-1,-1):
        #     if s[i] == " ":
        #         if ans:
        #             break
        #         continue
        #     ans = s[i] + ans
        # return len(ans)
        # _______________________________________
        # Method - 3
        ans = 0
        for i in range(len(s)-1,-1,-1):
            if s[i] == " ":
                if ans > 0:
                    break
                continue
            ans += 1
        return ans
