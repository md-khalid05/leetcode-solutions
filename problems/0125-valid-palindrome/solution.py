class Solution:
    def isPalindrome(self, s: str) -> bool:

        character = "".join(c for c in s if c.isalnum()).lower()
        n = len(character) 

        char = [0] * n

        if s == ' ':
            return True

        for i in range(n):
            char[i] = character[i]
        
        j = 0
        k = n-1

        while(j < k ):
            if char[j] != char[k]:
                return False
            
            if char[j] == char[k]:
                j += 1
                k -= 1
        return True
        
        

        
