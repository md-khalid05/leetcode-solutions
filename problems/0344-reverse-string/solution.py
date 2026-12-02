class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """

        n = len(s)
        mid = n // 2

        for i in range(mid):
            temp = s[i]
            s[i] = s[n - 1 - i]
            s[n - 1 - i] = temp

        
