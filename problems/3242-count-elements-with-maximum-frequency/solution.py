class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        freq = {}
        total = 0
        for i in range(len(nums)):
            freq[nums[i]] = freq.get(nums[i], 0 ) + 1
            total = max(freq[nums[i]],total)

        res = 0
        for j in freq:
            if freq[j] == total:
                res += total
        
        return res

        
