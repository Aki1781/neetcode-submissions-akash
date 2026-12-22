class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # Brute Force
            # for every element i, we find its own longest subseq
            # track length
            # O(n^2)
        
        # Dynamic Programming
            # dp[i] = length of longest subseq 
            #O(n^2)
        

        dp = [1] * len(nums)


        for i in range(len(nums)):
            for j in range(i, len(nums)):
                if nums[j] > nums[i]:
                    dp[j] = max(dp[i] + 1, dp[j])
        

        return max(dp)