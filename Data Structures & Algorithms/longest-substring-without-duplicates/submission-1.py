class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        long = 0
        l = 0
        unique = set()
        for i in range(len(s)):
            while s[i] in unique:
                unique.remove(s[l])
                l += 1
            unique.add(s[i])
            long = max(long, i - l + 1)
        
        return long