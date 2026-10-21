class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
        goal = len(nums) - 1

        for i in range(n - 1, -1, -1):
            if i + nums[i] >= goal:
                goal = i
        
        if goal == 0:
            return True

        return False
        
        
