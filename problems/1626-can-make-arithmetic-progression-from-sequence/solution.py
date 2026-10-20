class Solution:
    def canMakeArithmeticProgression(self, nums: list[int]) -> bool:
        nums.sort()
        d = nums[1] - nums[0]
        for i in range(1,len(nums)):
            if nums[i] - nums[i - 1] != d:
                return False
        return True
        
