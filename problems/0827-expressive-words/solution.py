class Solution:
    def expressiveWords(self, s: str, words: List[str]) -> int:

        def check(word):
            i = 0
            j = 0

            while i < len(s) and j < len(word):

                if s[i] != word[j]:
                    return False

                char = s[i]

                countS = 0
                countW = 0

                while i < len(s) and s[i] == char:
                    countS += 1
                    i += 1

                while j < len(word) and word[j] == char:
                    countW += 1
                    j += 1

                if countS < 3 and countS != countW:
                    return False

                if countS >= 3 and countW > countS:
                    return False

            return i == len(s) and j == len(word)

        result = 0

        for word in words:
            if check(word):
                result += 1

        return result
