class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hash_map = defaultdict(int)
        l = 0
        count = 0
        maxf = 0

        for r in range(len(s)):
            hash_map[s[r]]+=1
            maxf = max(maxf, hash_map[s[r]])

            while (r - l + 1) - maxf > k:
                hash_map[s[l]]-=1
                l+=1
            res = max(res, r - l + 1)
            
        return res

