class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        

        freq1 = {}
        freq2 = {}

        for i in ransomNote:
            freq1[i] = freq1.get(i, 0) + 1
            
        for j in magazine:
            freq2[j] = freq2.get(j, 0) + 1
            
        for k in freq1:
            if k in freq2:
                if freq1[k] >freq2[k]:
                    return False
            if k not in freq2:
                return False
        return True
        
        
        

