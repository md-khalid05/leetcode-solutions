class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        nums = 0
        l = []
        for i in range(n):
            nums = nums * 10 + digits[i]
        
        nums = nums + 1
        
        while (nums != 0):
            rem = nums % 10
            l.append(rem)
            nums = nums // 10
        l.reverse()
        return l 
        
       


        
