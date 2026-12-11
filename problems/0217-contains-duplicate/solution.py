class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        n = len(nums)
        freq = {}

        for i in range(n):
            freq[nums[i]] = freq.get(nums[i], 0 ) + 1
            if freq[nums[i]] >= 2:
                return True    
        return False        
