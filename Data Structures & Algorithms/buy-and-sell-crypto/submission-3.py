class Solution:
    def maxProfit(self, prices: List[int]) -> int:
       res = 0
       buy = prices[0]

       for num in prices:
            profit = num - buy
            res = max(res, profit)
            buy = min(buy, num)
        
       return res
