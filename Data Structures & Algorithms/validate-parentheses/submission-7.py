class Solution:
    def isValid(self, s: str) -> bool:
        #use a stack which pops the last elememnt 
        #convert string to char list and we 
        #do a comparison between first index and the value of pop()
        if len(s)== 1:
            return False
        strl = list()
        m = {")":"(", "}":"{","]":"["}
        for c in s:
            if c == "{" or c == "(" or c == "[":
                strl.append(c)
            elif (c == "}" or c == ")" or c == "]") and len(strl) !=0:
                last = strl.pop()
                if last != m[c]:
                    return False
        
        return len(strl)==0



        


