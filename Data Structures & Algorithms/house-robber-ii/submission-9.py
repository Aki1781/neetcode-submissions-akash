class Solution:
    def rob(self, nums: List[int]) -> int:
        # Brute Force
            # determine every possible valid house combination to rob
            # choose the max value
            # 2^n ways to make possible combos so O(2^n)
        # Dynamic Programming
            # dp[i] = max amount we can rob up to house i
            # run algorithm from first and last house respectively
            # O(n) TC and O(n) SC
        
        if len(nums) == 1:
            return nums[0]
        

        
        def rob(arr):
            if len(arr) == 0:
                return 0
            if len(arr) == 1:
                return arr[0]

            dp = [0] * len(arr)
            dp[0] = arr[0]
            dp[1] = max(arr[0], arr[1])

            for i in range(2, len(arr)):
                dp[i] = max(dp[i - 1], dp[i - 2] + arr[i])
            
            return dp[-1]

        
        return max(rob(nums[:len(nums) - 1]), rob(nums[1:]))