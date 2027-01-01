class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Brute Force
            # compute every single possible path or every position in our nums array
            # 2^n possible ways to combine the choices
            # TC is O(2^n)
        # Dynamic Programming
            # dp[i] = the boolean value of whether or not we can reach this spot i
        

        dp = [False] * (len(nums))
        dp[0] = True

        for i in range(1, len(nums)):
            for j in range(i):
                if dp[j] and nums[j] + j >= i:
                    dp[i] = True
                    break


        return dp[-1]