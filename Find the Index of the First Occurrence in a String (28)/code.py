class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        # Method - 1
        """a = 0
        b = 0
        while b < len(haystack):
            if needle[a] == haystack[b]:
                a += 1
                if a == len(needle):
                    return b+1-a
            else:
                if a > 0:
                    b = b-a
                    a = 0
            b += 1
        return -1"""
