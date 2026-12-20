class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # Brute Force
            # go every letter in one string, traverse second string to verify length
            # O(n x m) TC
        
        # Dynamic Programming
            # dp[i] = longest subsequence possible up to length i
        
        dp = [[0] * (len(text2) + 1) for _ in range(len(text1) + 1)]

        for i in range(1, len(text1) + 1):
            for j in range(1, len(text2) + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        
        return dp[len(text1)][len(text2)]
