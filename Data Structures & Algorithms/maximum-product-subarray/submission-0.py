class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curr_max = nums[0]
        curr_min = nums[0]
        res = nums[0]
            
            
        for i in range(1, len(nums)):
            candidates = (nums[i], nums[i] * curr_max, nums[i] * curr_min)
            curr_max = max(candidates)
            curr_min = min(candidates)
            res = max(res, curr_max)
        
        return res



            

            