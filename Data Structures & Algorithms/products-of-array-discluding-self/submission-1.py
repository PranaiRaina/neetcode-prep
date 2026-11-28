class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        product = 1
        zero = False

        for num in nums:
            if num == 0:
                zero = True
                continue
            product *= num

        for i in range(len(nums)):
            if zero and nums[i] != 0:
                output.append(0)
            elif nums[i] == 0:
                output.append(int(product))
            else:
                output.append(int(product / nums[i]))

        return output