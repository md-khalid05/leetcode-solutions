class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        ch = s.split()
        n = len(s)

        last = ch[-1]
        count = 0
        for i in last:
            count += 1
        
        return count
        
        
