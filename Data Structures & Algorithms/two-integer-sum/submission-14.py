class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = {}

        for i in range(len(nums)):
            val = nums[i]
            if val not in indices:
                indices[val] = i
            diff = target - val

            if diff in indices and indices[diff] != i:
                return [indices[diff], i]
        return []
