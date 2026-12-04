class Solution:
    def func(self,  i, j, matrix, dp):
        cols = len(matrix[0])
        if j < 0 or j >= cols:
            return float("inf")
        if i == 0:
            return matrix[i][j]
        if dp[i][j] != None:
            return dp[i][j]
        up = matrix[i][j] + self.func(i-1, j, matrix, dp)
        left = matrix[i][j] + self.func(i-1, j-1, matrix, dp)
        right = matrix[i][j] + self.func(i-1, j+1, matrix, dp)
        dp[i][j] = min(up, left, right)
        return dp[i][j]
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        mini = float("inf")
        rows = len(matrix)
        cols = len(matrix[0])
        dp =[[None for _ in range(cols)] for _ in range(rows)]
        for j in range(cols):
            mini = min(mini, self.func(rows-1, j, matrix, dp))
        return mini