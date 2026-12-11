class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:

        
        n = len(nums)
        left = 0
        Sum = 0
        min_len = n + 1
        for right in range(n):
            Sum += nums[right]

            while Sum >= target:
                length = right - left + 1
                min_len = min(min_len, length)

                Sum -= nums[left]
                left += 1
        
        if target > sum(nums):
            return 0
        else:
            return min_len









        
