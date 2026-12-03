class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        zero_idx = 0

        for i in range(n):
            if nums[zero_idx] == 0 and nums[i] != 0 :
                nums[zero_idx],nums[i] = nums[i],nums[zero_idx]
                zero_idx += 1
            else:
                if nums[zero_idx]!= 0:
                    zero_idx += 1
        
            
        
