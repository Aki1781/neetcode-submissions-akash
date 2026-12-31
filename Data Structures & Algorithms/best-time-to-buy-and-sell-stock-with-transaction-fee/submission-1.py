class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        # Brute Froce
            # compute every possible combination of buys and sells for a certain index
            # 2^n possible variations =
            # O(2^n)
        # Dyanmic Programming
            # dfs(index, holding) where it represents the index/day we are computing and whether we are holding stock or not.
            # We add memoization to make our TC O(n) SC O(n)
        
        dp = {}


        def dfs(index, holding):
            if index >= len(prices):
                return 0
            if (index, holding) in dp:
                return dp[(index, holding)]
            
            # holding?
                # y--> then we can sell with fee
                # n --> then we can buy with free
            res = 0
            if holding:
                res = max(dfs(index + 1, False) + prices[index] - fee, dfs(index + 1, True))
            else:
                res = max(dfs(index + 1, True) - prices[index], dfs(index + 1, False))
            

            dp[(index, holding)] = res
            return res
        
        return dfs(0, False)

