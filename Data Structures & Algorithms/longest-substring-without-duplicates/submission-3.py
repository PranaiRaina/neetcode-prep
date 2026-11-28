class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        unique = set()
        longest = 0
        length = 0
        
        for i in range(len(s)):
            if s[i] not in unique:
                unique.add(s[i])
                length +=1
            else:
                longest = max(longest, length)
                unique = set()
                unique.add(s[i])
                length = 1
        
        return longest
            

        
