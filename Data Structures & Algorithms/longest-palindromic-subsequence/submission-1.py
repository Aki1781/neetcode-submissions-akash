class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        # Brute Force
            # if string length is n then there are 2^n possible variations
            # TC is O(2^n)
        # Dynamic Programming
            # We can save repeated work
            # dp[i] = longest pali ss possible starting at i
            # We are keeping track of one state so TC is O(n x m)

        
        dp = {}


        def dfs(left, right):
            if left < 0 or right >= len(s) or left > right:
                return 0
            if left == right:
                return 1
            if (left, right) in dp:
                return dp[(left, right)]

            res = 0

            if s[left] == s[right]:
                res = 2 + dfs(left + 1, right - 1)
            else:
                res = max(res, dfs(left + 1, right), dfs(left, right - 1))

            dp[(left, right)] = res
            return res
        

        length = 0
        length = max(length, dfs(0, len(s) - 1))
        
        return length

            


        

