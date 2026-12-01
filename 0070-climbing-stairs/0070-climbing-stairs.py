class Solution:
    def climbStairs(self, n: int) -> int:
        # Recursion
        # if n == 0 or n == 1:
        #     return 1
        # return self.climbStairs(n-1) + self.climbStairs(n-2)
        # Dynamic Programming
        # dp = [-1]*(n+1)
        
        # def func(index, dp):
        #     if index == 0 or index == 1:
        #         return 1
        #     if dp[index] != -1:
        #         return dp[index]
        #     dp[index] = func(index-1, dp) + func(index-2, dp)
        #     return dp[index]
        # return func(n, dp)

        # # TABULIZATION
        # dp = [-1]*(n+1)
        # dp[0] = 1
        # if n >= 1:
        #     dp[1] = 1
        # for index in range(2, n+1):
        #     dp[index] = dp[index-1] + dp[index-2]
        # return dp[n]

        # TABULIZATION WITH SPACE OPTIMIZATION
        if n == 0:
            return 1
        prev = 1
        prev2 = 1
        for index in range(2, n+1):
            curr = prev + prev2
            prev2 = prev
            prev = curr
        return prev