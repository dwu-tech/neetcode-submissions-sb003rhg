class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        # two states are can we buy or can we sell
        # selling means we advance two over
        # buying means we take that current price, -1

        #start at the end, evaluate if we buy or sell at here


        dp = {}

        def dfs(i,buying):
            if i >= len(prices):
                return 0
            if (i,buying) in dp:
                return dp[(i,buying)]
            if not buying:
                val = max(prices[i] + dfs(i+2,True), dfs(i+1,False))
            else:
                val = max(-prices[i] + dfs(i+1,False), dfs(i+1,True))
            dp[(i,buying)] = val
            return val
        return dfs(0,True)
            
        