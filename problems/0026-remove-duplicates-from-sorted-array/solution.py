class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        n = len(nums)
        j = 0
        for i in range(n):
            if nums[i] != nums[j]:
                nums[j+1] = nums[i]
                j += 1
            
            else:
                continue
        count = j + 1
        return count
      
        
        
