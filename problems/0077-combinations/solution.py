class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:

        def helper(ans , i = 1):
            if len(ans) == k:
                return [ans]
            
            if  n - i + 1 < k - len(ans):
                return []
            
            take = helper(ans + [i], i + 1)
            skip = helper(ans , i + 1)

            return take + skip
        return helper([])
            
            





        
