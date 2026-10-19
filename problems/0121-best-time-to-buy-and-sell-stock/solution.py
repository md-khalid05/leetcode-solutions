class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        leftmax = prices[0]
        ultimax = 0
        for i in range(len(prices)):
            if prices[i] < leftmax:
                leftmax = prices[i]
            else:
                diff = prices[i] - leftmax
                ultimax = max(ultimax,diff)
        return ultimax

        
