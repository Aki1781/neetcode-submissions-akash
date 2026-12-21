class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # Brute Force
            # determine every possible way to convert word1 to word2
            # O(3^(len(word1) + len(word2)))
        
        # Dyanmic Programming
            # dp[i][j] = min number of ways to convert word1[::i] to word2[::j]
            # O(len(word1) x len(word2))
        
        dp = [[0] * (len(word2) + 1) for _ in range(len(word1) + 1)]

        for r in range(len(word1) + 1):
            dp[r][0] = r
        for c in range(len(word2) + 1):
            dp[0][c] = c
        

        for i in range(1, len(word1) + 1):
            for j in range(1, len(word2) + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]) + 1
        
        return dp[len(word1)][len(word2)]


        

        
