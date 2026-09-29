class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        freq = {}
        
        while n != 1:
            Sum = 0
            while n > 0:
                ld = n % 10
                Sum += ld ** 2
                n //= 10
        
            if Sum in freq:
                return False

            freq[Sum] = 1
            n = Sum   
        return True
        
