class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l,r = 0,0
        profit = prices[r]-prices[l]

        while r<len(prices):
            if prices[r]<prices[l]:
                l=r
            profit = max(profit, prices[r]-prices[l])
            r+=1
        return profit

