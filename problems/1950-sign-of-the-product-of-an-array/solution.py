class Solution:
    def signFunc(self,prod) -> int:
        if prod == 0:
            return 0
        elif prod > 0 :
            return 1
        else :
            return -1

    def arraySign(self, nums: list[int]) -> int:
        
        prod = 1
        for i in range(len(nums)):
            prod = prod * nums[i]
  
        res = self.signFunc(prod)

        return res



        
