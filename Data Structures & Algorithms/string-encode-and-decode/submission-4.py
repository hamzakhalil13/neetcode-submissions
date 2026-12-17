class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedStr = ""
        for s in strs:
            encodedStr += str(len(s)) + "#" + s
            #5#Hello5#World
        return encodedStr

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i 
            if s[j] != "#":
                j +=1
            lenW = int(s[i])
            i=j+1
            j= i + lenW
            decodedStr = s[i:j]
            res.append(decodedStr)
            i=j
        return res



      