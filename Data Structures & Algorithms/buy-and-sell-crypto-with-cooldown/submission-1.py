class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Brute Force
            # Compute every possible scenario of buying / selling each coin at each index/day

            # 2^n ways to compute this so TC is O(2^n) where in the len(prices)
        
        # Dyanmic Programming
            # Save repeated work done in BF
            # dp[i] = max profit we can make up to day i
            # O(n) TC
        

        dp = {}

        def dfs(index, holding):
            if index >= len(prices):
                return 0
            if (index, holding) in dp:
                return dp[(index, holding)]
            
            res = 0
            if holding:
                res += max(dfs(index + 2, False) + prices[index], dfs(index + 1, True))
            else:
                res += max(dfs(index + 1, True) - prices[index], dfs(index + 1, False))
            
            dp[(index, holding)] = res
            return res
        
        return dfs(0, False)