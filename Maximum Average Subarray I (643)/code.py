class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        # Method - 1
        """if k == len(nums):
            return sum(nums)/k
        result = float('-inf')
        a = 0
        while a+k <= len(nums):
            temp = 0
            c = 0
            while c < k:
                temp += nums[a]
                a += 1
                c += 1
            a -= k-1
            if temp > result:
                result = temp
        return result/k"""
        # Method - 2
        """temp = 0
        for i in range(k):
            temp += nums[i]
        result = temp
        for i in range(k,len(nums)):
            temp += nums[i]
            temp -= nums[i-k]
            if temp > result:
                result = temp
        return result/k"""
        # Method - 3
        temp = sum(nums[:k])
        result = temp
        for i in range(k,len(nums)):
            temp += nums[i]
            temp -= nums[i-k]
            if temp > result:
                result = temp
        return result/k
