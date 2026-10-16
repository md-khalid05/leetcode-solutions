class Solution:
    def largestPerimeter(self, nums: list[int]) -> int:
        nums.sort()
        n = len(nums)
        value = 0
        for i in range(1, n - 1):
            a = nums[i - 1]
            b = nums[i]
            c = nums[i + 1]

            if  a + b > c and a + c > b and b + c > a :
                sol = a + b + c

                value = max(sol, value)
        return value 
        
