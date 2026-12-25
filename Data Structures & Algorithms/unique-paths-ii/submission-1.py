class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        # Brute Force
            # compute every possible path then determine which ones have obstacles
            # 2 ^ (m + n) possible paths to the bottom right corner
            # TC = O(2^(m + n))
        
        # Dyanmic Programming
            # take our brute force and add memoization
            # our dp cache would hold the previously calculated numbers of paths from a certain point (r, c) to the end
            # TC O(m x n) SC O(m x n)
        
        ROWS, COLS = len(obstacleGrid), len(obstacleGrid[0])
        dp = { (ROWS -1, COLS - 1) : 1 }

        def dfs(r, c):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or obstacleGrid[r][c] == 1:
                return 0
            if (r, c) in dp:
                return dp[(r, c)]
            

            res = 0
            res += dfs(r + 1, c) + dfs(r, c + 1)

            dp[(r, c)] = res
            return res
        
        return dfs(0, 0)
            

