class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        temp = ""
        total = 0

        for char in s:
            if char in temp:
                temp = temp[temp.index(char) + 1 :]

            temp += char
            total = max(total, len(temp))

        return total

