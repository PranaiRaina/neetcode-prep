class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)

        for s in strs:
            ls = [0] * 26
            for c in s:
                val = ord('a') - ord(c)
                ls[val]+=1
            anagrams[tuple(ls)].append(s)
        return list(anagrams.values())
            
            
        

