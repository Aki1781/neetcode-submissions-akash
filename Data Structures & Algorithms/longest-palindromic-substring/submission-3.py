class Solution:
    def longestPalindrome(self, s: str) -> str:
        # 2 pointer approach
            # odd length --> start at middle index
            # even length --> start at middles indices adjacent
            # while in bounds, we compare
        
        left, right = len(s) // 2, len(s) // 2
        best = ""

        # odd case
        for i in range(len(s)):
            left, right = i, i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if (right - left + 1) > len(best):
                    best = s[left : right + 1]

                left -= 1
                right += 1
            
            left, right = i, i + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if (right - left + 1) > len(best):
                    best = s[left : right + 1]
                left -= 1
                right += 1
        
        return best