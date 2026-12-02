class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        zero = 0
        one = 0
        two = 0

        for i in range(n):
            if nums[i] == 0:
                zero += 1
            if nums[i] == 1:
                one += 1
            if nums[i] == 2:
                two += 1
        
        length = zero + one + two
        for j in range(zero):
            nums[j] = 0
        for k in range(zero,zero + one):
            nums[k] = 1
        for l in range(zero + one , length):
            nums[l] = 2

        

        
