class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        freq = {}
        n = len(candyType)
        half = n // 2

        for i in candyType:
            freq[i] = freq.get(i, 0) + 1
        
        count = 0

        for j in freq:
            count += 1
        
        if count >= half:
            return half
        else:
            return count
        
