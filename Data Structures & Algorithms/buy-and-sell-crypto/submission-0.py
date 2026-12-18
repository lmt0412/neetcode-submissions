class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        ans = 0

        for sell in prices:
            ans = max(ans, sell - buy)
            buy = min(buy, sell)

        return ans