class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        # Brute Force
            # go through every possible corrdinate and determine the largest square
            # 2^(m + n) possibilities if we go down and right only.
            # O(2^(m + n))
        # Dynamic Programming
            # We do a similar approach where dfs(r, c) is determining the largest square posible starting at (r, c)
            # We add memoization to reduce repeated work
            # O(m x n)
        
        res = 0
        ROWS, COLS = len(matrix), len(matrix[0])
        dp = {}

        def dfs(r, c):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or matrix[r][c] == "0":
                return 0
            if (r, c) in dp:
                return dp[(r, c)]
            
            curr_area = 1
            side = 1

            down = dfs(r + 1, c) 
            right = dfs(r, c + 1)
            diagonal = dfs(r + 1, c + 1)
            
            side = 1 + min(down, right, diagonal)

            dp[(r, c)] = side
            return side
        

        for r in range(ROWS):
            for c in range(COLS):
                if matrix[r][c] == "1":
                    res = max(res, dfs(r, c))
        
        return res * res
        

            

