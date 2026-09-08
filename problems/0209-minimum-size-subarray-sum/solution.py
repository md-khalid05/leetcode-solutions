class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        n = len(nums)
        left = 0
        minLength = float('inf')
        windowSum = 0
        
        for right in range(n):
            windowSum = windowSum + nums[right]
            
            while windowSum >= target:
                minLength = min(minLength,right - left + 1)
                
                windowSum -= nums[left]
                left += 1
        
        if minLength == float('inf'):
            return 0
        
        return minLength

        
