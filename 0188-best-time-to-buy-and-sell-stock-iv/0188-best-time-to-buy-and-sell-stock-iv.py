class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n = len(prices)

        dp = [[[-1 for _ in range(k+1)] for _ in range(2)] for _ in range(n+1)]

        # Base case: No days left
        for buy in range(2):
            for limit in range(k+1):
                dp[n][buy][limit] = 0

        # Base case: No transactions left
        for index in range(n+1):
            for buy in range(2):
                dp[index][buy][0] = 0

        # Tabulation
        for index in range(n-1, -1, -1):
            for buy in range(2):
                for limit in range(1, k+1):

                    if buy == 1:
                        buyp = -prices[index] + dp[index+1][0][limit]
                        not_buy = dp[index+1][1][limit]

                        profit = max(buyp, not_buy)

                    else:
                        sell = prices[index] + dp[index+1][1][limit-1]
                        not_sell = dp[index+1][0][limit]

                        profit = max(sell, not_sell)

                    dp[index][buy][limit] = profit

        return dp[0][1][k]