class Solution:

    def encode(self, strs: List[str]) -> str:
        string = "100".join(strs)
        return string

    def decode(self, s: str) -> List[str]:
        ls = s.split("100")
        return ls