class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = 0
        high = 1
        res = 0
        while high < len(prices):
            if prices[low] < prices[high]:
                diff = prices[high] - prices[low]
                res = max(res, diff)
            else:
                low = high
            high += 1
        return res