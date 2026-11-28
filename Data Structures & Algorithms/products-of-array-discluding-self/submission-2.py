class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = [1] * n

        zero = 0
        product = 1

        for num in nums:
            if num == 0:
                zero += 1
                continue
            product *= num

        for i in range(n):
            if zero == n:
                output[i] = 0
            elif zero and nums[i] != 0:
                output[i] = 0
            elif nums[i] == 0:
                output[i] = int(product)
            else:
                output[i] = int(product / nums[i])

        return output