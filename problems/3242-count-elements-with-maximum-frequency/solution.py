class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:

        freq = {}

        for i in range (len(nums)):
            if nums[i] not in freq:
                freq[nums[i]] = freq.get(nums[i], 0) + 1
            else:
                freq[nums[i]] += 1
        large = 0
        for j in freq:
            if freq[j] > large:
                large = freq[j]
        ans = 0
        for j in freq:
            if freq[j] == large:
                ans += freq[j]
        return ans        
