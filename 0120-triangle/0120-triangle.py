class Solution:
    # def func(self, i, j,dp, triangle):
    #     r = len(triangle)
    #     if i == r - 1:
    #         return triangle[i][j]
    #     if dp[i][j] != float("inf"):
    #         return dp[i][j]
    #     down = triangle[i][j] + self.func(i+1, j,dp, triangle)
    #     diagonal = triangle[i][j] + self.func(i+1, j+1,dp, triangle)
    #     dp[i][j] = min(down, diagonal)
    #     return dp[i][j]
    # def minimumTotal(self, triangle: list[list[int]]) -> int:
    #     r = len(triangle)
    #     dp = [[float("inf") for _ in range(r)] for _ in range(r)]

    #     return self.func(0,0,dp, triangle)
    # def minimumTotal(self, triangle: list[list[int]]) -> int:
    #     r = len(triangle)
    #     dp = [[-1 for _ in range(r)] for _ in range(r)]
    #     for j in range(r):
    #         dp[r-1][j] = triangle[r-1][j]
    #     for i in range(r-2,-1,-1):
    #         for j in range(0,i+1):
    #             down = triangle[i][j] + dp[i+1][j]
    #             diagonal = triangle[i][j] + dp[i+1][j+1]
    #             dp[i][j] = min(down, diagonal)
    #     return dp[0][0]

    def minimumTotal(self, triangle: list[list[int]]) -> int:
        r = len(triangle)
        prev = [-1 for _ in range(r)]
        for j in range(0,r):
            prev[j] = triangle[r-1][j]
        for i in range(r-2, -1, -1):
            curr = [-1]*(r+1)
            for j in range(0,i+1):
                down = triangle[i][j] + prev[j]
                diagonal = triangle[i][j] + prev[j+1]
                curr[j] = min(down, diagonal)
            prev = curr
        return prev[0]
