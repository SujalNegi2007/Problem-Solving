class Solution:
    def climbStairs(self, n: int) -> int:
        # Try - 1 (Takes Lot of time)
        """def ways(n):
            if n <= 3:
                return n
            return ways(n-1) + ways(n-2)
        return ways(n)"""
        # Try - 2 (Use Dict to save time as storing values that already came)
        """store = {}
        def ways(n):
            if n <= 3:
                return n
            if n not in store:
                store[n] = ways(n-1) + ways(n-2)
            return store[n]
        return ways(n)"""
