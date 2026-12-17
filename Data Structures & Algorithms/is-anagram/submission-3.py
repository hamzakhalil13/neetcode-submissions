class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #create a map for each string
        #loop through each string seprately
      #add the key and value
        #increment the valye if its already present
        #compare the 2 maps to each other

        sMap = dict()
        tMap = dict()

        for char in s:
            if char not in sMap:
                sMap[char]= 1
            else:
                sMap[char] +=1

        for char in t:
            if char not in tMap:
                tMap[char]= 1
            else:
                tMap[char] +=1
        
        if sMap == tMap:
            return True
        else: return False