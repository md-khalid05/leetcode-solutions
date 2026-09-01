class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if (n < 0):
            return False
        count = 0
        while(n != 0):
            lastDigit = n & 1
            if lastDigit == 1:
                count += 1
            n = n >> 1
        
        if count == 1:
            return True

        else:
            return False    
        
