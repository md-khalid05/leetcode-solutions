class Solution:
    def countAsterisks(self, s: str) -> int:
        count = 0
        inside_bar = False
        for ch in s:
            if ch == '|':
                inside_bar = not inside_bar
            elif ch == '*' and not inside_bar:
                count += 1
        return count
        
