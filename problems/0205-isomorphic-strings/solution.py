class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        freq1 = {}
        freq2 = {}

        for f1,f2 in zip(s,t):
            if f1 in freq1 and freq1[f1] != f2:
                return False

            if f2 in freq2 and freq2[f2] != f1:
                return False
            
            freq1[f1] = f2
            freq2[f2] = f1
        return True

        

        
        



        
