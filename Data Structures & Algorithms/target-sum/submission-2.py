class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # Brute Force
            # go through every possible combination
            # There are 2^n possibilities where n in the number of nums
            # TC is O(2^n)
        # Dynamic Programming
            # use same approach but introduce memoization to reduce repeated work
            # Goes from 2^n to O(n)
        
        dp = { (target, len(nums)): 1 }


        def dfs(curr, index):
            if (curr, index) in dp:
                return dp[(curr, index)]
            if index == len(nums):
                if curr == target:
                    return 1
                else:
                    return 0
            
            res = 0
            # we can either take an add, take a subtract, or skip
            res += dfs(curr + nums[index], index + 1) + dfs(curr - nums[index], index + 1)

            dp[(curr, index)] = res
            return res
        
        return dfs(0, 0)
