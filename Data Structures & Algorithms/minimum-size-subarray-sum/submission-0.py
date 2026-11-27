class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        count = 0
        min_len = float('inf')
        for r in range(len(nums)):
            count += nums[r]
            while count >= target:
                min_len = min(min_len, r-l+1)
                count -= nums[l]
                l+=1
            
        return min_len if min_len != float('inf') else 0
            