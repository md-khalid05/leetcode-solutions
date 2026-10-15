class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        ch1 = list(word1)
        ch2 = list(word2)

        m = len(ch1)
        n = len(ch2)

        counter = 0
        merge = []
        while counter < m and counter < n:
            merge.append(ch1[counter])
            merge.append(ch2[counter])
            counter += 1
        
        merge.extend(ch1[counter:])
        merge.extend(ch2[counter:])
        
        return "".join(merge)

        
