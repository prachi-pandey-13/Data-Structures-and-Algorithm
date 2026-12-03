class Solution:
    # RECURSION
    # def func(self, i, j):
    #     if i == 0 and j == 0:
    #         return 1
    #     if i < 0 or j < 0:
    #         return 0
    #     up = self.func(i-1, j)
    #     left = self.func(i, j-1)
    #     return up + left
    # def uniquePaths(self, m: int, n: int) -> int:
    #     return self.func(m-1,n-1)

    # DYNAMIC PROGRAMMING
    # def func(self, i, j, dp):
    #     if i == 0 and j == 0:
    #         return 1
    #     if i < 0 or j < 0:
    #         return 0
    #     if dp[i][j] != -1:
    #         return dp[i][j]
    #     up = self.func(i-1, j, dp)
    #     left = self.func(i, j-1, dp)
    #     dp[i][j] = up + left
    #     return dp[i][j]

    # def uniquePaths(self, m: int, n: int) -> int:
    #     dp = [[-1 for _ in range(n)] for _ in range(m)]
    #     return self.func(m-1, n-1, dp)

    # TABULIZATION
    # def uniquePaths(self, m: int, n: int) -> int:
    #     dp = [[-1 for _ in range(n)] for _ in range(m)]
    #     dp[0][0] = 1
    #     for i in range(0,m):
    #         for j in range(0,n):
    #             if i == 0 and j == 0:
    #                 continue
    #             if i > 0:
    #                 up = dp[i-1][j]
    #             else:
    #                 up = 0
    #             if j > 0:
    #                 left = dp[i][j-1]
    #             else:
    #                 left = 0
    #             dp[i][j] = up + left
    #     return dp[m-1][n-1]

    # Tabulization with Spae Optimization
    def uniquePaths(self, m: int, n: int) -> int:
        prev = [0]*n
        for i in range(m):
            curr = [0]*n
            for j in range(n):
                if i == 0 and j == 0:
                    curr[0] = 1
                    continue
                if i > 0:
                    up = prev[j]
                else:
                    up = 0
                if j > 0:
                    left = curr[j-1]
                else:
                    left = 0
                curr[j] = up + left
            prev = curr.copy()
        return prev[n-1]

