class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        k = 0
        j = n - 1
        for i in range(n):
            if nums[k] + nums[j] == target:
                return [k + 1,j + 1]
            elif nums[k] + nums[j] > target:
                j -= 1
            else:
                k += 1

            
        
