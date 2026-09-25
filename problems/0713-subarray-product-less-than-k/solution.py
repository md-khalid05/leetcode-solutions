class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k <= 1:
            return 0
        left = 0
        n = len(nums)
        prod = 1
        count = 0

        for right in range(n):
            prod = prod * nums[right]

            while prod >= k and left <= right:
                prod //= nums[left]
                left += 1
            length = right - left + 1
            count += length
        return count

        
