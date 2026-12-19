class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_strs = ""
        for s in strs:
            encoded_strs += "#" + str(len(s)) + s
        
        return encoded_strs
        ##5Hello#5World


    def decode(self, s: str) -> List[str]:
        res = []

        for i,c in enumerate(s):
            if c == "#":
                lenW = int(s[i+1]) + 2
                word = s[i+2:lenW+i]
                res.append(word)
        
        return res







      