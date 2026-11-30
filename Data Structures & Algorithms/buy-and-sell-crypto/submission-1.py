class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        MaxNetprofit = Netprofit = 0
        for i in range(1,len(prices)):
            if Netprofit == 0 and prices[i]-prices[i-1] < 0:
                continue
            elif Netprofit == 0 and prices[i]-prices[i-1] > 0:
                Netprofit = prices[i]-prices[i-1] 
            elif Netprofit + (prices[i]-prices[i-1]) > 0:
                Netprofit += (prices[i]-prices[i-1])
            elif Netprofit + (prices[i]-prices[i-1]) <= 0:
                Netprofit = 0    
            MaxNetprofit = max(MaxNetprofit,Netprofit)
        return MaxNetprofit
        