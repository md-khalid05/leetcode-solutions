class Solution:
    def numberOfSteps(self, nums: int) -> int:
        def helper(nums,c = 0) -> int:

            if nums == 0:
                return c
                
            if nums % 2 == 0:
                return helper(nums // 2 , c + 1)
            else:
                return helper(nums - 1, c + 1)
        return helper(nums, 0)


