class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        n = len(arr)
        windowSum = 0
        count = 0
        left = 0

        for right in range(n):
            windowSum += arr[right]

            if right - left + 1 == k:
                avg = windowSum // k

                if avg >= threshold:
                    count += 1

                windowSum -= arr[left]
                left += 1

        return count 

        
