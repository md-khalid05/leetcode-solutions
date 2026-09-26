class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        word = list(word)

        if ch not in word:
            return ''.join(word)
        else:

            pos = word.index(ch)

            word[:pos+1] = word[:pos+1][::-1]

            return ''.join(word)
        
