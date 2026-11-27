class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ls = set()
        for i in range(len(nums)):
            val = target - nums[i]
            if val in nums and nums.index(val)!= i:
                ls.add(i)
                ls.add(nums.index(val))
        return list(ls)