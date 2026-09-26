import re
class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        numbers = re.findall(r"[-+]?\d+", s)
        num = list(map(int, numbers))
        n = len(num)

        for i in range(1,n):
            if num[i-1] >= num[i]:
                return False
        return True


        

        
        
