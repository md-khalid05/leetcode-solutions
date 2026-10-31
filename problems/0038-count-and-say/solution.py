class Solution:
    def countAndSay(self, n: int) -> str:

        curr = "1"

        for _ in range(n - 1):

            result = []
            i = 0

            while i < len(curr):

                j = i

                while j < len(curr) and curr[j] == curr[i]:
                    j += 1

                count = j - i

                result.append(str(count))
                result.append(curr[i])

                i = j

            curr = "".join(result)

        return curr
