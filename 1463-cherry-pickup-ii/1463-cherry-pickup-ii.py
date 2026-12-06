class Solution:
    def solve(self, i, j1, j2, grid, dp):
        m = len(grid)
        n = len(grid[0])
        if j1 < 0 or j2 < 0 or j1 >= n or j2 >= n:
            return 0
        if i == m-1:
            if j1 == j2:
                return grid[i][j1]
            return grid[i][j1] + grid[i][j2]
        if dp[i][j1][j2] !=-1:
            return dp[i][j1][j2]
        maxi = 0
        for new_j1 in range(-1, 2):
            for new_j2 in range(-1, 2):
                if j1 == j2:
                    ans = grid[i][j1] + self.solve(i+1, j1+new_j1, j2+new_j2, grid, dp)
                else:
                    ans = grid[i][j1] + grid[i][j2] + self.solve(i+1, j1+new_j1, j2+new_j2, grid, dp)
                maxi = max(maxi, ans)
                dp[i][j1][j2] = maxi
        return dp[i][j1][j2]


    def cherryPickup(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        dp = [[[-1 for _ in range(n)] for _ in range(n)] for _ in range(m)]
        return self.solve(0,0,n-1, grid, dp)