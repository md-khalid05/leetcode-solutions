class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        
        def helper(ans , i = 0):
            if i >= len(nums):
                return [ans]
            
            take = helper(ans + [nums[i]], i + 1)
            skip = helper(ans, i + 1)
            return take + skip
        return helper([])


        
