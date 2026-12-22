class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # Brute Force
            # start at a single element and expand until we == target
            # if ever > target // 2 --> return False
            # O(2^n)
        
        # Dyanmic Programming
            # dp[sum] = if sum is possible not not (T/F)
            # our aim is to reach sum(nums) // 2 (if even)
        
        total_sum = sum(nums)

        if total_sum % 2 != 0:
            return False
        
        target = total_sum // 2
        dp = {target : True}


        def dfs(curr, index):
            if curr == target:
                return True
            if curr > target or index >= len(nums):
                return False
            if (curr, index) in dp:
                return dp[(curr, index)]
            
            dp[(curr, index)] = dfs(curr + nums[index], index + 1) or dfs(curr, index + 1)

            return dp[(curr, index)]
        
        return dfs(0, 0)