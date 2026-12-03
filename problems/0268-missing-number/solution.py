class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        total = (n*(n+1)) // 2
        Sum = sum(nums)

        missing_no = total - Sum
        return missing_no
        
