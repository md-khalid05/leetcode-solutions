class Solution:
    def mergeAlternately(self, s1: str, s2: str) -> str:
        n = len(s1)
        m = len(s2)
        
        i = 0
        j = 0
        res = ""
        while i < n and j < m:
            res += s1[i]
            res += s2[j]
            i += 1
            j += 1
        
        res += s1[i:]
        res += s2[j:]
            
        return res
        
