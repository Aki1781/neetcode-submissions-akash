class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Brute Force
            # count every path using DFS
            # O(m x n)
        # DFS + Dp
            # keep track of 2 states --> row, col
        dp = {}
        dp[(m - 1, n - 1)] = 1

        def dfs(r, c):
            if r < 0 or r >= m or c < 0 or c >= n:
                return 0
            # dp check
            if (r, c) in dp:
                return dp[(r, c)]

            res = dfs(r + 1, c) + dfs(r, c + 1)

            dp[(r, c)] = res
            return res
        
        return dfs(0, 0)
