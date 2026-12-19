class Solution:
    def encode(self, strs: List[str]) -> str:
        encodedStr = ""
        for s in strs:
            encodedStr += str(len(s)) + "#" + s
            #5#World
        return encodedStr

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len (s):
            j = i 
            while s[j] != "#":
                j +=1
            lenW = int(s[i:j])
            i = j +1
            j = i + lenW
            res.append(s[i:j])
            i = j
        
        return res








      