class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        lst = []
        for i in range(2*len(nums)):
            val = i % len(nums)
            lst.append(nums[val])
        return lst


        
