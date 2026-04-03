class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = collections.defaultdict(int)

        dp[(0,0)] = 1

        for i in range(m):
            for j in range(n):
                cur = 0
                if i > 0:
                    cur += dp[(i-1,j)]
                if j > 0:
                    cur += dp[(i,j-1)]
                dp[(i,j)] += cur
        return dp[(m-1,n-1)]