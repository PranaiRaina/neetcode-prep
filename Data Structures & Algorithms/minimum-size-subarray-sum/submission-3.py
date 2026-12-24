class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l = 0
        count = 0
        n = len(nums)
        res = n+1

        for r in range(n):
            count += nums[r]

            while l <= r and count >= target:
                res = min(res, r-l+1)
                count -= nums[l]
                l+=1
            
        return res if res != (n+1) else 0


