class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        # Brute Force
            # we calculate every possible cmbination of takes
            # 2^n possible variations -> O(2^n)
        # Dynamic Programming
            # dp[i] = the most money we can obtain up to index i
            # linear scan --> O(n) TC
            # dp array --> O(n) SC
            # upper bound sort --> O(nlogn)

        count = Counter(nums)
        new_nums = sorted(count)

        
        if len(new_nums) == 1:
            return new_nums[0] * count[new_nums[0]]
        
        dp = [0] * len(new_nums)
        dp[0] = new_nums[0] * count[new_nums[0]]
        
        if new_nums[0] + 1 == new_nums[1]:
            dp[1] = max(new_nums[0] * count[new_nums[0]], new_nums[1] * count[new_nums[1]])
        else:
            dp[1] = (new_nums[0] * count[new_nums[0]]) + (new_nums[1] * count[new_nums[1]])

        for i in range(2, len(new_nums)):
            if new_nums[i - 1] + 1 == new_nums[i]:
                dp[i] = max(dp[i - 1], dp[i - 2] + (new_nums[i] * count[new_nums[i]]))
            else:
                dp[i] = dp[i - 1] + (new_nums[i] * count[new_nums[i]])

        return dp[-1] 

