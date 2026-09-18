class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        n = len(nums)
        seen = {0: -1}
        Sum = 0

        for i in range(len(nums)):
            Sum += nums[i]

            remainder = Sum % k

            if remainder in seen:
                if i - seen[remainder] >= 2:
                    return True
            else:
                seen[remainder] = i

        return False
        
