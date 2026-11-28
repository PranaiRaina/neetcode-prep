class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        sorted_set = set(sorted(nums))
        return sorted_set
        count = 1
        longest = 0

        for num in sorted_set:
            if (num + 1) in sorted_set:
                count += 1
            else:
                longest = max(longest, count)
                count = 1
        return longest
    
