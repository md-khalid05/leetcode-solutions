class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        j = 2
        for i in range(2,n):
            if nums[j - 2] !=nums[i]:
                nums[j] = nums[i]
                j += 1
        return j 
        
