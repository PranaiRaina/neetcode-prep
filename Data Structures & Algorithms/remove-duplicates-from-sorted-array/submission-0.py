class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = 1
        while l < len(nums) -1:
            if nums[l] == nums[l-1]:
                del nums[l-1]
            elif nums[l] == nums[l+1]:
                del nums[l+1]
            else:
                l+=1
        return len(nums)