class Solution:

    def encode(self, strs: List[str]) -> str:

        string = str(len(strs)) + "/".join(strs) 
        return string

    def decode(self, s: str) -> List[str]:
        s = s[1:]
        ls = s.split("/")
        return ls