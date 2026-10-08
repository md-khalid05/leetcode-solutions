class Solution(object):
    def singleNonDuplicate(self, nums):
        n = len(nums)
        if n < 2:
            return nums[n - 1]

        for i in range(n - 1):

            if i == 0:
                if nums[i] != nums[i + 1]:
                    return nums[i]

            if i == n - 2:
                i = i + 1
                if nums[i] != nums[i - 1]:
                    return nums[i] 
            else:
                if (nums[i] != nums[i - 1]) and (nums[i] != nums[i + 1]):
                    return nums[i]
            
               

        
