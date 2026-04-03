class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        cols = set()
        diag = set()
        negDiag = set()

        res = []
        board = [["."] * n for i in range(n)]

        def dfs(r):
            if r == n:
                copy = ["".join(row) for row in board]
                res.append(copy)
                return 
            for j in range(len(board[0])):
                if j not in cols and r - j not in negDiag and r+j not in diag:
                    cols.add(j)
                    negDiag.add(r-j)
                    diag.add(r+j)
                    board[r][j] = "Q"
                    dfs(r+1)
                    board[r][j] = "."
                    diag.remove(r+j)
                    negDiag.remove(r-j)
                    cols.remove(j)
        dfs(0)
        return res