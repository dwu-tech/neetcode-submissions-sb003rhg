class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        # two states are can we buy or can we sell
        # selling means we advance two over
        # buying means we take that current price, -1

        #start at the end, evaluate if we buy or sell at here


        buyingDp = [0] * len(prices)
        sellingDp = [0] * len(prices)
        buyingDp[-1] = -prices[-1]
        sellingDp[-1] = prices[-1]
        buyingDp.append(0)
        sellingDp.append(0)

        #prices=[1,3,4,0,4]

        #Buying  0 0 0 4 -4
        #Selling 0 0 0 0 4

        for i in range(len(prices) - 2, -1,-1):
            buyingDp[i] = max(-prices[i] + sellingDp[i+1], buyingDp[i+1])
            sellingDp[i] = max(prices[i] + buyingDp[i+2], sellingDp[i+1])
        return max(0,buyingDp[0])
    

        
            
        