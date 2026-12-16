class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n = len(prices)

        ahead = [[0 for _ in range(k+1)] for _ in range(2)]

        for index in range(n-1, -1, -1):
            curr = [[0 for _ in range(k+1)] for _ in range(2)]

            for buy in range(2):
                for limit in range(1, k+1):

                    if buy == 1:
                        buyp = -prices[index] + ahead[0][limit]
                        not_buy = ahead[1][limit]

                        profit = max(buyp, not_buy)

                    else:
                        sell = prices[index] + ahead[1][limit-1]
                        not_sell = ahead[0][limit]

                        profit = max(sell, not_sell)

                    curr[buy][limit] = profit

            ahead = curr

        return ahead[1][k]