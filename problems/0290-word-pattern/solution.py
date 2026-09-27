class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:

        words = s.split()
        if len(words) != len(pattern):
            return False

        

        char = {}
        word = {}

        for c,w in zip(pattern,words):

            if c in char and char[c] != w:
                return False
            if w in word and word[w] != c:
                return False
            
            char[c] = w
            word[w] = c
        
        return True


        
