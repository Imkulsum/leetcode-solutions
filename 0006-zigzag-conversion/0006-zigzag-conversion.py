class Solution:
    def convert(self, s, numRows):
        # with 1 row (or more rows than characters) nothing changes
        if numRows == 1 or numRows >= len(s):
            return s

        rows = [''] * numRows
        row = 0
        step = 1                      # +1 going down, -1 going up

        for ch in s:
            rows[row] += ch
            if row == 0:
                step = 1              # hit the top, start going down
            elif row == numRows - 1:
                step = -1             # hit the bottom, start going up
            row += step

        return ''.join(rows)