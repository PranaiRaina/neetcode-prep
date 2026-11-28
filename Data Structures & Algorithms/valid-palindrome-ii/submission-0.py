class Solution:
    def validPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1
        to_delete = 0

        maps = defaultdict(int)

        while l <=r:
            maps[s[l]] +=1
            maps[s[r]] +=1
            m = (l+r) // 2
            if (maps[s[l]] % 2 == 1 or maps[s[r]] % 2 == 1) and (l != m or r != m):
                to_delete += 1
            l+=1 
            r-=1
        
        return to_delete <= 1
            

    #ababas
