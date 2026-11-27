class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        res = 0
        unique = defaultdict(int)

        for r in range(len(s)):
            unique[s[r]]+=1
            while unique[s[r]] > 1:
                unique[s[l]] -= 1
                l+=1
            res = max(res, (r-l+1))
        return res


#abcdb