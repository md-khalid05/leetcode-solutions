class Solution:
    def findMin(self, nums: list[int]) -> int:

        n = len(nums)
        small = float("inf")

        for i in range(n):
            if nums[i] < small:
                small = nums[i]
        return small
        
