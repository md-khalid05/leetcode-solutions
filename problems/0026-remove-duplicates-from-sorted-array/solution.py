class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        j = 1
        for i in range(n):
            if nums[j - 1] != nums[i]:
                nums[j] = nums[i]
                j += 1
        
        return j
        
