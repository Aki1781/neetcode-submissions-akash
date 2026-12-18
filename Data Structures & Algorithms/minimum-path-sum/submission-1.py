class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        # Brute Force
            # using dfs, we track all possible paths to bottomright corner
            # O(2^(m+n))
        
        # Dynamic Programming + DFS
            # save 2 states to avoid recomputation of paths
            # O(m + n)
        
        ROWS, COLS = len(grid), len(grid[0])
        dp = { (ROWS - 1, COLS - 1) : grid[ROWS - 1][COLS - 1] }

        def dfs(r, c):
            if r >= ROWS or c >= COLS:
                return float("inf")
            if (r, c) in dp:
                return dp[(r, c)]
            

            res = min(dfs(r + 1, c), dfs(r, c + 1)) + grid[r][c]

            dp[(r, c)] = res
            return res
        
        return dfs(0, 0)