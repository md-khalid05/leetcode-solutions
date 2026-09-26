class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        n = len(s)
        count = 0
        for ch in s:
            if ch == letter:
                count += 1
        
        res = int((count / n) * 100)
        return res
        
