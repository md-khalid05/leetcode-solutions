class Solution:
    def largestAltitude(self, gain: list[int]) -> int:

        maxValue = 0
        currVal = 0
        for i in range(len(gain)):
            currVal += gain[i]
            maxValue = max(maxValue, currVal)
        return maxValue
        
