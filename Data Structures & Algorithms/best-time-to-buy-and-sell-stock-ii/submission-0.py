class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        res = 0

        for i in range(len(prices)):
            profit = prices[i] - buy
            if profit > 0:
                res += profit
                buy = prices[i]
            else:
                buy = min(buy, prices[i])
        return res