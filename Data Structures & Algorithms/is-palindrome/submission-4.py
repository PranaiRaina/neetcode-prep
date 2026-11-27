class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join([char.lower() for char in s if char.isalnum()])
        res = True

        for i in range(len(s)):
            if s[i] != s[len(s) - i -1]:
                res = False
        
        return res