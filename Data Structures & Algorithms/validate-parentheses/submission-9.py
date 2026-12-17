class Solution:
    def isValid(self, s: str) -> bool:
        #use a stack which pops the last elememnt 
        #convert string to char list and we 
        #do a comparison between first index and the value of pop()
        strl = list()
        m = {")":"(", "}":"{","]":"["}
        for c in s:
            if c in m:
                if strl and strl[-1] == m[c]:
                    strl.pop()
                else:
                    return False
            else:
                strl.append(c)
        
        if not strl:
            return True
        else:
            return False


        


