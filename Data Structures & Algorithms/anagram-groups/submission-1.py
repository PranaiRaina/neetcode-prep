class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ls_dict = defaultdict(list)
        
        for s in strs:
            count = [0] * 26

            for char in s:
                count[ord(char) - ord("a")] += 1

            ls_dict[tuple(count)].append(s)

        return list(ls_dict.values())


            
            
            
        

