class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or len(s) <= numRows:
            return s
        
        rows = [""] * numRows

        c_rows = 0  # current row
        dir = 1     # direction

        for ch in s:
            rows[c_rows] += ch

            if c_rows == 0:
                dir = 1
            
            elif c_rows == numRows - 1:
                dir = -1
            
            c_rows += dir
        
        return "".join(rows)

