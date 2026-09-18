class Solution:
    def findSubarrays(self, nums: list[int]) -> bool:
        n = len(nums)
        seen = {}
        left = 0
        Sum = 0

        for right in range(n):
            Sum += nums[right]

            length = right - left + 1

            if length == 2:
                if Sum in seen:
                    return True

                seen[Sum] = seen.get(Sum, 0) + 1

                Sum -= nums[left]
                left += 1

        return False        
