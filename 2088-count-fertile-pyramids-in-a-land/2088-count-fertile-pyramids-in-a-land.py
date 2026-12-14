class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(g):
            m, n = len(g), len(g[0])
            dp = [[0] * n for _ in range(m)]
            ans = 0
            for i in range(m - 2, -1, -1):
                for j in range(1, n - 1):
                    if g[i][j] == 1 and g[i+1][j-1] == 1 and \
                       g[i+1][j] == 1 and g[i+1][j+1] == 1:
                        dp[i][j] = 1 + min(dp[i+1][j-1], dp[i+1][j], dp[i+1][j+1])
                        ans += dp[i][j]
            return ans

        return count(grid) + count(grid[::-1])