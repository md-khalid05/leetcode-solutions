class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        val = 0
        lst = []
        for i in range(len(nums)):
            val += nums[i]
            lst.append(val)
        return lst
            
        
        

        
