class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return "0"
        string = str(len(strs)) + "/".join(strs) 
        return string

    def decode(self, s: str) -> List[str]:
        if s == "0":
            return []
        s = s[1:]
        ls = s.split("/")
        return ls