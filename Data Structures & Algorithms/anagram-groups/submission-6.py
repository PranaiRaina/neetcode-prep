class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for s in strs:
            sort_s = sorted(s)
            groups[tuple(sort_s)].append(s)
    
        return [val for val in groups.values()]



            
            
            
        

