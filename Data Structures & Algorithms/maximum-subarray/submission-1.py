class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best = float('-inf')
        res = float('-inf')

        for i in range(len(nums)):
            if best < 0:
                best = nums[i]
            else:
                best += nums[i]
            
            res = max(res, best)
        return res

    