class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return ""
        string = "/".join(strs)
        return string

    def decode(self, s: str) -> List[str]:
        if len(s) == "":
            return []
        ls = s.split("/")
        return ls