class Solution:
    def validPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1
        to_delete = 0

        while l <=r:
            if s[l] != s[r]:
                if s[l] == s[r-1]:
                    to_delete += 1
                    r-=1
                elif s[l+1] == s[r]:
                    to_delete += 1
                    l+=1
                else:
                    return False
            else:
                l+=1
                r-=1
        
        return to_delete <= 1
            

    #ababas
