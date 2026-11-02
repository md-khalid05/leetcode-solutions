from collections import defaultdict
from bisect import bisect_right

class Solution:
    def numMatchingSubseq(self, s: str, words: List[str]) -> int:

        positions = defaultdict(list)

        # Preprocessing
        for i, ch in enumerate(s):
            positions[ch].append(i)

        count = 0

        for word in words:

            prev = -1
            matched = True

            for ch in word:

                if ch not in positions:
                    matched = False
                    break

                idx = bisect_right(positions[ch], prev)

                if idx == len(positions[ch]):
                    matched = False
                    break

                prev = positions[ch][idx]

            if matched:
                count += 1

        return count
