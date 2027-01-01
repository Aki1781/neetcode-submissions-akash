class Solution:
    def numSquares(self, n: int) -> int:
        # Brute Force
            # for a given specific n, we compute every possible combination of perfect squares sum where it equals n and then we take the shortest one.
            # 2^m possible combinations
            # TC is going to be O(2^m)
        
        # Dynamic Programming
            # dp[i] = least number of perfect squares to sum to i
            # O(n) TC with O(n) SC
        

        dp = [float("inf")] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for val in range(math.isqrt(i) + 1):
                dp[i] = min(dp[i], dp[i - (val * val)] + 1)
        
        return dp[-1]