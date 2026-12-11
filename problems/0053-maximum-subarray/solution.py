class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        curr = maxx = nums[0]

        for i in range(1,n):
            curr = max(nums[i],curr + nums[i])

            maxx = max(maxx,curr)
  
        return maxx 

        
