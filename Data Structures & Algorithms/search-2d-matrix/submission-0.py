class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        # binary search from start to end using some math
        # our range should be
        # 0 to 11 basically,
        # index // rows, % column should give us our desired value?
        

        ROWS = len(matrix)
        COLS = len(matrix[0])

        l = 0
        r = ROWS * COLS - 1

        while l <= r:
            cur = (l+r)//2

            i,j = cur // COLS, cur % COLS

            if matrix[i][j] > target:
                r = cur - 1
            elif matrix[i][j] < target:
                l = cur + 1
            else:
                return True
        return False
        