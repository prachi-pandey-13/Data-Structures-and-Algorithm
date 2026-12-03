class Solution:
    # RECURSION
    # def func(self, i, j, arr):
    #     if i == 0 and j == 0:
    #         return 1
    #     if i < 0 or j < 0:
    #         return 0
    #     if arr[i][j] == 1:
    #         return 0
    #     up = self.func(i-1, j, arr)
    #     left = self.func(i, j-1, arr)
    #     return up + left
    # def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
    #     m = len(obstacleGrid)
    #     n = len(obstacleGrid[0])
    #     return self.func(m-1, n-1, obstacleGrid)

    # # DYNAMIC PROGRAMMING
    # def func(self, i, j, arr, dp):
    #     if i == 0 and j == 0:
    #         if arr[i][j] == 1:
    #             return 0
    #         return 1
    #     if i < 0 or j < 0:
    #         return 0
    #     if arr[i][j] == 1:
    #         return 0
    #     if dp[i][j] != -1:
    #         return dp[i][j]
    #     up = self.func(i-1, j, arr, dp)
    #     left = self.func(i, j-1, arr, dp)
    #     dp[i][j] = up+left
    #     return dp[i][j]

    # def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
    #     m = len(obstacleGrid)
    #     n = len(obstacleGrid[0])
    #     dp = [[-1 for _ in range(n)] for _ in range(m)]
    #     return self.func(m-1, n-1, obstacleGrid, dp)

    # Tabulization
    
    # def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
    #     m = len(obstacleGrid)
    #     n = len(obstacleGrid[0])
    #     dp = [[-1 for _ in range(n)] for _ in range(m)]
    #     if obstacleGrid[0][0] == 1:
    #         return 0
    #     dp[0][0] = 1
    #     for i in range(m):
    #         for j in range(n):
    #             if i == 0 and j == 0:
    #                 continue
    #             if obstacleGrid[i][j] == 1:
    #                 dp[i][j] = 0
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
    
    # Tabulation with space optimization
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        prev = [0]*n
        for i in range(m):
            curr = [0]*n
            for j in range(n):
                if i == 0 and j == 0:
                    if obstacleGrid[0][0] == 1:
                        return 0
                    curr[0] = 1
                    continue
                    
                if obstacleGrid[i][j] == 1:
                    curr[j] = 0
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


