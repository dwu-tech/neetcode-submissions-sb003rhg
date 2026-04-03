class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # if we see a lower val, we should always choose 
        #To buy on that day, each day check max profit


        buy = prices[0]
        maxProfit = 0

        for i in range(1,len(prices)):
            if prices[i] < buy:
                buy = prices[i]
            else: maxProfit = max(maxProfit, prices[i] - buy)
        return maxProfit



        