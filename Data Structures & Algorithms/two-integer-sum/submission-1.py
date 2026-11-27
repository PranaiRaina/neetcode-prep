class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ls = {}
        for i, val in enumerate(nums):
            diff = target - val
            if diff in ls:
                return [ls[diff], i]
            ls[val] = i