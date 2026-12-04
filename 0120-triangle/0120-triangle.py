class Solution:
    def func(self, i, j,dp, triangle):
        r = len(triangle)
        if i == r - 1:
            return triangle[i][j]
        if dp[i][j] != float("inf"):
            return dp[i][j]
        down = triangle[i][j] + self.func(i+1, j,dp, triangle)
        diagonal = triangle[i][j] + self.func(i+1, j+1,dp, triangle)
        dp[i][j] = min(down, diagonal)
        return dp[i][j]
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        r = len(triangle)
        cols = len(triangle[0])
        dp = [[float("inf") for _ in range(r)] for _ in range(r)]

        return self.func(0,0,dp, triangle)