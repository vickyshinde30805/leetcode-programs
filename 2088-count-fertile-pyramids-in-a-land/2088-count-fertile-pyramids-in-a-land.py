class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(inverse):
            dp = [[0] * n for _ in range(m)]
            ans = 0

            rows = range(m - 1, -1, -1) if inverse else range(m)

            for i in rows:
                for j in range(n):
                    if grid[i][j] == 0:
                        continue

                    # Base case
                    if (inverse and i == m - 1) or (not inverse and i == 0):
                        dp[i][j] = 1
                    else:
                        ni = i + 1 if inverse else i - 1

                        left = dp[ni][j - 1] if j > 0 else 0
                        mid = dp[ni][j]
                        right = dp[ni][j + 1] if j < n - 1 else 0

                        dp[i][j] = 1 + min(left, mid, right)

                    ans += dp[i][j] - 1

            return ans

        return count(False) + count(True)