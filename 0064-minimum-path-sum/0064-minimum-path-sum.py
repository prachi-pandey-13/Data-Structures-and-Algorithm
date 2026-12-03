class Solution:
    # RECURSION
    # def func(self, i, j, grid):
    #     if i == 0 and j == 0:
    #         return grid[0][0]
    #     if i < 0 or j < 0:
    #         return float("inf")
    #     up = grid[i][j] + self.func(i-1, j, grid)
    #     left = grid[i][j] + self.func(i, j-1, grid)
    #     return min(up, left)
    # def minPathSum(self, grid: list[list[int]]) -> int:
    #     m = len(grid)
    #     n = len(grid[0])
    #     return self.func(m-1, n-1, grid)

    # # DYNAMIC PROGRAMMING
    # def func(self, i, j, grid, dp):
    #     if i == 0 and j == 0:
    #         return grid[0][0]
    #     if i < 0 or j < 0:
    #         return float("inf")
    #     if dp[i][j] != -1:
    #         return dp[i][j]
    #     up = grid[i][j] + self.func(i-1, j, grid, dp)
    #     left = grid[i][j] + self.func(i, j-1, grid, dp)
    #     dp[i][j] = min(up, left)
    #     return dp[i][j]
    # def minPathSum(self, grid: list[list[int]]) -> int:
    #     m = len(grid)
    #     n = len(grid[0])
    #     dp = [[-1 for _ in range(n)] for _ in range(m)]
    #     return self.func(m-1, n-1, grid, dp)

    # TABULIZATION
    # def minPathSum(self, grid: list[list[int]]) -> int:
    #     m = len(grid)
    #     n = len(grid[0])
    #     dp = [[-1 for _ in range(n)] for _ in range(m)]
    #     dp[0][0] = grid[0][0]
    #     for i in range(0,m):
    #         for j in range(0, n):
    #             if i == 0 and j == 0:
    #                 continue
    #             if i > 0:
    #                 up = dp[i-1][j]
    #             else:
    #                 up = float("inf")
    #             if j > 0:
    #                 left = dp[i][j-1]
    #             else:
    #                 left = float("inf")
    #             dp[i][j] = grid[i][j] +  min(up, left)
    #     return dp[m-1][n-1]

        # Tabulaization with space optimization

    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        prev = [0]*n
        for i in range(m):
            curr = [0]*n
            for j in range(n):
                if i == 0 and j == 0:
                    curr[0] = grid[0][0]
                    continue
                if i > 0:
                    up = prev[j]
                else:
                    up = float("inf")
                if j > 0:
                    left = curr[j-1]
                else:
                    left = float("inf")
                curr[j] = grid[i][j] + min(up, left)
            prev = curr.copy()
        return prev[n-1]