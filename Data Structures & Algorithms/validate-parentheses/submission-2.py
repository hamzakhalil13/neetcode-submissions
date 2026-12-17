class Solution:
    def isValid(self, s: str) -> bool:
        #use a stack which pops the last elememnt 
        #convert string to char list and we 
        #do a comparison between first index and the value of pop()

        strl = list(s)
        #[(,[,{,},],)]
        i=0
        m = {")":"(", "}":"{","]":"["}
        while i < len(strl):
            last = strl.pop()
            if strl[i] != m[last]:
                return False
            i+=1
        
        return True


