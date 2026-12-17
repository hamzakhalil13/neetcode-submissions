class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs)>0:
            encodedStr = " ".join(strs)
            return encodedStr

    def decode(self, s: str) -> List[str]:
        decodedStr = s.split(" ")
        return decodedStr