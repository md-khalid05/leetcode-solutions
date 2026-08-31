class Solution:
    def countBits(self, n: int) -> List[int]:
        num = []
        for i in range(0,n+1):
            result = 0
            count = 0
            if i == 0:
                num.append(0)
                continue
            temp = i
            while (temp > 0):
                lastBit = temp & 1
                if lastBit == 1:
                    count += 1
                temp = temp >> 1 
            result = count
            num.append(result)
        return num


        
