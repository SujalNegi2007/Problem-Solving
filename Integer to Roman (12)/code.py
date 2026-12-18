class Solution:
    def romanToInt(self, s: str) -> int:
        seen = {'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
        result = 0
        if len(s) > 1:
            for i in range(len(s)-1):
                if seen[s[i]] >= seen[s[i+1]]:
                    result += seen[s[i]]
                else:
                    result -= seen[s[i]]
            result += seen[s[-1]]
        else:
            result = seen[s]
        return result
