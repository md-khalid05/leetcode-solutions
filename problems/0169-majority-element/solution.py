class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)

        majority = n // 2

        return nums[majority]
        
