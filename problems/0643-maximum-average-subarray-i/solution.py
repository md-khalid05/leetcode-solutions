class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        n = len(nums)
        maxSum = float('-inf')
        windowSum = 0
        left = 0
        for right in range(n):
            windowSum += nums[right]

            if right-left+1 == k:
                maxSum = max(maxSum,windowSum)
                windowSum -= nums[left]
                left +=1

        return float(maxSum)/k        
