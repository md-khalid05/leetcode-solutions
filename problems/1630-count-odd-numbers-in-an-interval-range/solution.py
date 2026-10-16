class Solution:
    def countOdds(self, low: int, high: int) -> int:


        if low % 2 == 0 and high % 2 == 0:
            temp = high - low
            return temp // 2
        else:
            temp = high - low + 1
            if (temp) % 2 == 0:
                return temp // 2
            else:
                return (temp - 1) // 2 + 1
            
       


