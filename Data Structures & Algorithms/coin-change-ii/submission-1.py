class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # Brute Force
            # compute every possible coins variation and compare against amount
            # creating 2^n sublists so TC is O(2^n)
        
        # Dyanmic Programming
            # cutdown repeated work in decision tree
            # decision of take coin or not take coin
        
        dp = { (len(coins) - 1, amount) : 1 }

        def dfs(curr, index):
            if (index, curr) in dp:
                return dp[(index, curr)]
            if curr > amount or index >= len(coins):
                return 0

            res = 0
            res += dfs(curr + coins[index], index) + dfs(curr, index + 1)
            
            dp[(index, curr)] = res
            return res
        
        return dfs(0, 0)