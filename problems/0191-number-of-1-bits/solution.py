class Solution(object):
    def hammingWeight(self, n):
        """
        :type n: int
        :rtype: int
        """
        result = 0
        while(n != 0):
            lastBit = n & 1
            if lastBit == 1:
                result += 1
            n = n >> 1
        return result    
        
