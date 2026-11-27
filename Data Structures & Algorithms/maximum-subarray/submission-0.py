class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxsub = nums[0]
        count = 0
        for num in nums:
            if count < 0:
                count = 0
            count += num
            maxsub = max(maxsub, count)
        return maxsub