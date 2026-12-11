class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        freq = {}
        mid = (len(nums) + 1) // 2
        for i  in range(n):
            freq[nums[i]] = freq.get(nums[i], 0) + 1

        for j in freq:
            if freq[j] >= mid:
                return j



        

