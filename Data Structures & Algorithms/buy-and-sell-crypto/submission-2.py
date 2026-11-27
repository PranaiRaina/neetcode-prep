class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mins = float("inf")
        profit = 0

        for i in range(len(prices)):
            if prices[i] < mins:
                mins = prices[i]
            if profit < prices[i] - mins:
                profit = prices[i] - mins
        return profit
