class Solution:
    def tribonacci(self, n: int) -> int:
        

        dp = [0] * (n+1)
        if n  == 0:
            return 0
        if n == 1 or n == 2:
            return 1
        for i in range(1,n+1):
            if i == 1 or i == 2:
                dp[i] = 1
            else:
                dp[i] = dp[i-2] + dp[i-1] + dp[i-3]
        return dp[n]


        