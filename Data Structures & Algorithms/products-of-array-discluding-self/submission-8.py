class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n
        pref = [1] * n
        suf = [1] * n
        prod = 1
        prod2 = 1
        for i in range(1, n):
            pref[i] = prod * nums[i-1]
            prod *= nums[i-1]
        for i in range(n-1, 0, -1):
            suf[i-1] = prod2 * nums[i]
            prod2 *= nums[i]
        
        for i in range(n):
            res[i] = pref[i] * suf[i]
        return res



            