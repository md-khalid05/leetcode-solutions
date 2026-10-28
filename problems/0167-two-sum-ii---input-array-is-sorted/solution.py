class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        nums = numbers
        n = len(nums)
        j = n - 1
        res = [0] * 2
        k = 0
        for i in range(n):
            if nums[k] + nums[j] == target:
                res[0] = k + 1
                res[1] = j + 1
                return res 
            else:
                if nums[k] + nums[j] > target:
                    j -= 1
                elif nums[k] + nums[j] < target:
                    k += 1
        
