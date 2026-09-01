class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        reverse = 0
        min_size = -2**31
        max_size = 2**31 -1
        while(x > 0):
            rem = x % 10
            if ((reverse < min_size // 10) or (reverse > max_size // 10)):
                return 0
            reverse = (reverse * 10) + rem
            x = x // 10
        
        return reverse*sign
        
        
