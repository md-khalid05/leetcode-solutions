class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        currentSum = nums[0]
        maxSum = nums[0]
        for left in range(1,n):
            currentSum = max(nums[left],currentSum + nums[left])
            maxSum = max(maxSum,currentSum)    
        return maxSum
