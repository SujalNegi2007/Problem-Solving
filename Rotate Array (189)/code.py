class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # Method - 1
        # n = len(nums)
        # k = k % n
        # while k > 0:
        #     temp = nums[n-1]
        #     for i in range(0, n):
        #         nums[i], temp = temp, nums[i]
        #     k -= 1
        # _______________________________________
        # Method - 2
        # n = len(nums)
        # k = k % n
        # nums[:] = nums[n-k:] + nums[:n-k]
        # _______________________________________
        # Method - 3 (Not Completed Yet!)
        # n = len(nums)
        # k = k % n
        # a = 0
        # if n % 2 == 1:
        #     temp = nums[a+k]
        # while a+k < n and a < k:
        #     nums[a], nums[a+k] = nums[n-k+a], nums[a]
        #     a += 1
        # if n % 2 == 1:
        #     nums[n-1] = temp
