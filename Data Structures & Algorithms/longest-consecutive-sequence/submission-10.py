class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        best = 0
        res = 0

        for num in nums:
            if (num-1) not in numSet:
                start = num
                count = 1
                while start in numSet:
                    res = max(res, count)
                    start+=1
                    count+=1
        return res