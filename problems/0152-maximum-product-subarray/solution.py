class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = 1
        suffix = 1
        result = nums[0]

        for i in range(n):

            if prefix == 0:
                prefix = 1

            if suffix == 0:
                suffix = 1

            prefix *= nums[i]
            suffix *= nums[n - 1 - i]

            result = max(result, prefix, suffix)

        return result
        
        
