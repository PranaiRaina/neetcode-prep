class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = False
        unique_set = set()

        for val in nums:
            if val in unique_set:
                seen = True
            unique_set.add(val)
        
        return seen

        
        
