class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        seen = {}

        for i in range(n):
            search = target - nums[i]

            if search in seen:
                return[seen[search],i]
            
            seen[nums[i]] = i
        
        
        
