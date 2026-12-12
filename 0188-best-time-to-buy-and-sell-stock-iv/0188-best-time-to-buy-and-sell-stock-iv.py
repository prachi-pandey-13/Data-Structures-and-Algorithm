
class Solution:
    def func(self, index, buy, limit, prices, dp):
        if index == len(prices) or limit == 0:
            return 0

        if dp[index][buy][limit] != -1:
            return dp[index][buy][limit]

        if buy == 1:
            buy_p = -prices[index] + self.func(index+1, 0, limit, prices, dp)
            not_buy = self.func(index+1, 1, limit, prices, dp)
            profit = max(buy_p, not_buy)

        else:
            sell = prices[index] + self.func(index+1, 1, limit-1, prices, dp)
            not_sell = self.func(index+1, 0, limit, prices, dp)
            profit = max(sell, not_sell)

        dp[index][buy][limit] = profit
        return dp[index][buy][limit]

    def maxProfit(self, k: int, prices: list[int]) -> int:
        n = len(prices)

        dp = [[[-1 for _ in range(k+1)] for _ in range(2)] for _ in range(n)]

        return self.func(0, 1, k, prices, dp)
