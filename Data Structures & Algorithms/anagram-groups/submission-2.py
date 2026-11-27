class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for val in strs:
            new_dict = {}
            for char in val:
                if char not in new_dict:
                    new_dict[char] = 1
                else:
                    new_dict[char] += 1
            res[tuple(sorted(new_dict.items()))].append(val)
        
        return list(res.values())


            
            
            
        

