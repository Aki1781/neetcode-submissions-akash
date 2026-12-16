class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # Brute Force
            # loop through s, for every loop for s, traverse the wordDict to determine if a match exists.
            # O(len(s) * len(wordDict))
        
        words = set()
        dp = [False] * (len(s) + 1)
        dp[0] = True

        for word in wordDict:
            words.add(word)
        
        index = 0

        for index in range(1, len(s) + 1):
            for w in words:
                start = index - len(w)
                if start >= 0 and dp[start] and s[start : index] == w:
                    dp[index] = True
                    break
        
        return dp[len(s)]
        
            
        

