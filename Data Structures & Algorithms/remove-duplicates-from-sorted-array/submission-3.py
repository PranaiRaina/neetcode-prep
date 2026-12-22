class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        read = 0
        write = 0
        n = len(nums)
        while read < n:
            nums[write] = nums[read]
            write+=1
            read+=1
            while read < n and nums[read] == nums[write-1]:
                read+=1
        return write

       
            

        