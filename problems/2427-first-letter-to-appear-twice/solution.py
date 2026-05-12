class Solution:
    def repeatedCharacter(self, s: str) -> str:

        d={}
        for i in s:
            if i in d.keys():
                d[i]+=1
                if d[i] == 2:
                    break
            else:
                d[i]=1
        for i in d:
            if d[i] == 2:
                return i
