class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        indices = {}
        count = 0

        if len(nums) == 1:
            return 1
            
        for i in range(len(nums)):
            indices[i] = nums[i]
        
        for num in nums:
            if num + +1 in indices.values():
                count+=1
        
        return count