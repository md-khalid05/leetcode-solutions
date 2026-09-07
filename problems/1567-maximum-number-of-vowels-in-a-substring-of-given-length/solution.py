class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        vowels = set("aeiou")
        left = 0
        ans = 0
        count = 0
        n = len(s)

        for right in range(n):
            if s[right] in vowels:
                count += 1

            length = right - left + 1

            if length == k:
                ans = max(ans,count)
                if s[left] in vowels:
                    count -= 1
                left += 1
        return ans        
