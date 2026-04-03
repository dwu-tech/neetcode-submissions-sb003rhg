class Solution:
    def totalNQueens(self, n: int) -> int:
        cols = set()
        diag = set()
        negDiag = set()

        def dfs(r):
            if r >= n:
                return 1
                
            
            result = 0
            for j in range(n):
                if j not in cols and r+j not in diag and r-j not in negDiag:
                    cols.add(j)
                    diag.add(r+j)
                    negDiag.add(r-j)
                    result += dfs(r+1)
                    cols.remove(j)
                    diag.remove(r+j)
                    negDiag.remove(r-j)
            return result
        return dfs(0)

        # 0 1 2
        # 1 1 1,2
        # 20 21 22
            

        