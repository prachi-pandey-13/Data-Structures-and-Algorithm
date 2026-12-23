class Solution:
    def findLength(self, nums1: list[int], nums2: list[int]) -> int:
        n = len(nums1)
        m = len(nums2)

        dp = [[-1 for _ in range(m+1)] for _ in range(n+1)]

        maxi = 0

        for ind2 in range(m+1):
            dp[0][ind2] = 0

        for ind1 in range(n+1):
            dp[ind1][0] = 0

        for ind1 in range(1, n+1):
            for ind2 in range(1, m+1):

                if nums1[ind1-1] == nums2[ind2-1]:
                    dp[ind1][ind2] = 1 + dp[ind1-1][ind2-1]
                    maxi = max(maxi, dp[ind1][ind2])

                else:
                    dp[ind1][ind2] = 0

        return maxi