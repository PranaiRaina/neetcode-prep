class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = {}

        for i in range(len(nums)):
            indices[nums[i]] = i
            diff = target - nums[i]

            if diff in indices and indices[diff] != i:
                return [indices[diff], i]
        return []
