class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        nums.sort()
        n = len(nums)
        for i in range(n):
            if i == 0:
                if nums[i] == nums[i + 1]:
                    return nums[i]
            elif i == n - 1:
                if nums[i - 1] == nums[i]:
                    return nums[i]
            else:
                if nums[i] == nums[i + 1]:
                    return nums[i]
        
