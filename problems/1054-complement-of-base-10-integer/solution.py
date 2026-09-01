class Solution:
    def bitwiseComplement(self, n: int) -> int:
        if n == 0: return 1

        num = n
        mask = 0

        while(num != 0):
            mask = mask << 1 | 1
            num = num >> 1

        return (~n) & mask        
