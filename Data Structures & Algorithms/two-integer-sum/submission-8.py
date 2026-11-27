class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
      indices = {}

      for i, num in enumerate(nums):
          indices[num] = i
      
      for j, num in enumerate(nums):
        val = target - num
        if val in indices and indices[val] != j:
          return [j, indices[val]]

      

