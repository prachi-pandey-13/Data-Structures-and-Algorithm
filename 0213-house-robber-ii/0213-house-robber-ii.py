class Solution:
    def solve(self, nums):
        n = len(nums)
        prev = nums[0]
        prev2 = 0
        for index in range(n):
            if index > 1:
                pick = nums[index] + prev2
            else:
                pick = nums[index]
            not_pick = prev
            curr = max(pick, not_pick)
            prev2 = prev
            prev = curr
        return prev

    def rob(self, nums: list[int]) -> int:
        # TABULATION WITH SPACE OPTIMIZATION
        n = len(nums)
        if n == 1:
            return nums[0]
        ans1 = self.solve(nums[0:n-1])
        ans2 = self.solve(nums[1:n])
        return max(ans1, ans2)