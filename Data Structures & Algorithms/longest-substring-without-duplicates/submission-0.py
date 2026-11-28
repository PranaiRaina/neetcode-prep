class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        long = 0
        count = 0
        unique = set()
        for i in range(len(s)):
            if s[i] not in unique:
                unique.add(s[i])
                count += 1
                long = max(long, count)
            else:
                count = 1
        
        return long