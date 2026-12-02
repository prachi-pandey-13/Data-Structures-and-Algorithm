class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [-1]*n
        def func(index, dp):
            if index == 0:
                return nums[index]
            if index < 0:
                return 0
            if dp[index] != -1:
                return dp[index]
            pick = nums[index] + func(index-2, dp)
            not_pick = 0 + func(index-1, dp)
            dp[index] = max(pick, not_pick)
            return dp[index]
        return func(n-1, dp)
        