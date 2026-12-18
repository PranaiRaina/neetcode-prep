class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res = ""
        pre = 0
        ref = strs[0]
        for i in range(len(ref)): #3 chars
            for s in strs:
                if i == len(s) or s[i] != ref[i]: 
                    return res
            res += ref[i]
        return res
            
            