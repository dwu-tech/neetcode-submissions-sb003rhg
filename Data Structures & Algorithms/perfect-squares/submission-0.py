class Solution:
    def numSquares(self, n: int) -> int:
        # given our target of  n,
        # we can try
        # while i^2 < n:
        # check if dp[i] can meet that
        #so there is one way to reach one, 
        #if i^2 - n == 0 that means we can reach it right

        #so for n, we can try up to as long as i^2 < n

        # so for 5, we try dp[i-1], dp[i-4]

        dp = [float("inf")] * (n+1)
        dp[0] = 0
      
       # try 2
        for i in range(1,len(dp)):
            j = 0
            
            while j*j <= n:
                dp[i] = min(dp[i],dp[i - (j*j)] + 1)
                j += 1
        return dp[n]

                
        