class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        freq = {}

        for i in range(len(nums)):
            freq[nums[i]] = freq.get(nums[i], 0) + 1
        
        for j in  freq:
            if freq[j] == 1:
                return j

        
