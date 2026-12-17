class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        counts1 = {}
        counts2= {}
        for c in s1:
            counts1[c] = counts1.get(c,0) + 1
        for c in s2:
            counts2[c] = counts2.get(c,0) + 1

        for c in s1:
            if counts1[c] == counts2[c]:
                continue
            else:
                return False
        
        return True