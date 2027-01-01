class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Brute Force
            # compute every single possible path or every position in our nums array
            # 2^n possible ways to combine the choices
            # TC is O(2^n)
        # Dynamic Programming
            # dp[i] = the boolean value of whether or not we can reach this spot i
            # TC is going to O(n^2) due to the nested loop and SC is going to be O(n)
        

        farthest = 0

        for i in range(len(nums)):
            if i > farthest:
                return False
            
            farthest = max(farthest, i + nums[i])
        
        return True