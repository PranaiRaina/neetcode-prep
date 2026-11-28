class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = {}

        for i in range(len(nums)):
            val = nums[i]
            if val not in indices:
                indices[val] = i
            diff = target - cal

            if indices[diff] and indices[diff] != i:
                return [indices[diff], i]
        return []
