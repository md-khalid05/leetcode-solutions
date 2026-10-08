class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        freq = {}
        n = len(nums)

        for i in range(n):
            freq[nums[i]] = freq.get(nums[i], 0) + 1
        
        for j in freq:
            if freq[j] == 1:
                return j
        
