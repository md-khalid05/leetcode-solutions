class Solution:
    def findTheDifference(self, s: str, t: str) -> str:

        s = sorted(s)
        t = sorted(t)

        S = list(s)
        T = list(t)

        count = 0

        while count < len(S) and count < len(T):
            if S[count] != T[count]:
                return (T[count])
            count += 1
        
        temp = []
        if count < len(T):
            temp.append(T[count])
            count += 1

        return "".join(temp)  
            
        
