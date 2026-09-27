class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:

        freq = {}

        for ch in arr:
            freq[ch] = freq.get(ch, 0) + 1
        
        count = 0
        for j in freq:
            if freq[j] == 1:
                count += 1
            
            if count == k:
                return j
        return ""        
