class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        freq = {}

        for i in range(n):
            aim =  target - nums[i] 
            if aim in freq:
                return [freq[aim], i]
            
            freq[nums[i]] = i

        
        
        
