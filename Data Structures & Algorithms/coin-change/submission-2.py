class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # Brute Force
            # take largest coin until coin > amount,
            # then reduce coin val
            # does not mean we get min number of coins
        
        # dynamic programming
            # dp[i] = min number of coins to reach i 
            # i = the amount
            # dp[i] = min of (dp[i - coin] + 1, dp[i])
        
        dp = [float("inf")] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for coin in coins:
                if (i - coin) >= 0:
                    dp[i] = min(dp[i - coin] + 1, dp[i])
        

        if dp[-1] == float("inf"):
            return -1
        else:
            return dp[-1]