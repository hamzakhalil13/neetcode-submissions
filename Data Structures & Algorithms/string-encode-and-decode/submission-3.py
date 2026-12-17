class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedStr= ""
        for s in strs:
            encodedStr = encodedStr + str(len(s)) + s 
        return encodedStr


    def decode(self, s: str) -> List[str]:
        res = []
        decodedStr=""
        for i,c in enumerate(s):
            if not c.isdigit():
                continue
            else:
                lenS = int(c)
                l = i+1
                while l < len(s) and not s[l].isdigit() :
                    decodedStr += s[l]
                    l +=1
                res.append(decodedStr)
                decodedStr = ""
        
        return res

