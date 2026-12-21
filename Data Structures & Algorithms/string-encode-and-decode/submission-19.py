class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_strs = ""
        for s in strs:
            encoded_strs += str(len(s)) + "#" + s
        
        return encoded_strs
        #5#Hello5#World
        # i      j


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0 

        while i < len(s):
            j = i
            while s[j] != '#':
                j +=1
            lenw = int(s[i:j])
            i = j+1
            j = i+ lenw
            word = s[i:j]
            res.append(word)
            i = j
 
            res.append(word)


            

        
        return res







      