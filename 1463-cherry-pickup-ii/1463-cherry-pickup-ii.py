class Solution:
    def cherryPickup(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        prev = [[-1 for _ in range(n)] for _ in range(n)]
        for j1 in range(n):
            for j2 in range(n):
                if j1 == j2:
                    prev[j1][j2] = grid[m-1][j1]
                else:
                    prev[j1][j2] = grid[m-1][j1] + grid[m-1][j2]
        for i in range(m-2, -1, -1):
            curr = [[-1 for _ in range(n)] for _ in range(n)]
            for j1 in range(n):
                for j2 in range(n):
                    maxi = 0
                    for new_j1 in range(-1, 2):
                        for new_j2 in range(-1, 2):
                            if j1 + new_j1 < 0 or j2 + new_j2 < 0 or j1 + new_j1 >= n or j2 + new_j2 >= n:
                                ans = float("-inf")
                            elif j1 == j2:
                                ans = grid[i][j1] + prev[j1+new_j1][j2+new_j2]
                            else:
                                ans = grid[i][j1] + grid[i][j2] + prev[j1+new_j1][j2+new_j2]
                            maxi = max(maxi, ans)
                    curr[j1][j2] = maxi
            prev = curr
        return prev[0][n-1]
