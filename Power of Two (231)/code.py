class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        while n != 2:
            if n % 2 != 0:
                if n == 1:
                    return True
                return False
            elif n == 0:
                return False
            n = n/2
        return True
