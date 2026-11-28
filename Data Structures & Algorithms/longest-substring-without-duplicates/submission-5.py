class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        unique = set()
        count = 0
        res = 0

        for char in s:
            if char not in unique:
                unique.add(char)
                count+=1
                res = max(res, count)
            else:
                unique.remove(char)
                count = 0
        return res
        
