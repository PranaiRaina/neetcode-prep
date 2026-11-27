class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ls = [1] * len(nums)

        pre = 1
        for i in range(len(nums)):
            ls[i] = pre
            pre *= nums[i]

        post = 1
        for i in range(len(nums)-1, -1, -1):
            ls[i] *= post
            post *= nums[i]

        return ls
