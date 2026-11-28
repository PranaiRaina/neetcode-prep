class Solution:

    def encode(self, strs: List[str]) -> str:
        string = "/".join(strs)
        return string

    def decode(self, s: str) -> List[str]:
        ls = s.split("/")
        return ls