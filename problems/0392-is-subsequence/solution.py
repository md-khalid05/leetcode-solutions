class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        j = 0
        k = 0

        res = ""
        while len(s) > j and len(t) > k:
            if s[j] == t[k]:
                j += 1

            k += 1
        return j == len(s)

