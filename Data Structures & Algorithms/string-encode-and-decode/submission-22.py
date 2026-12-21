class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for s in strs:
            encoded_str += str(len(s)) + "#" + s
        
        return encoded_str


    def decode(self, s: str) -> List[str]:
        res=[]
        i = 0

        while i < len(s):
            j=i
            while s[j] != '#':
                j+=1
            lenw = int(s[i:j])
            i = j+1
            j = i + lenw
            word = s[i:j]
            res.append(word)
            i=j
        
        return res






      