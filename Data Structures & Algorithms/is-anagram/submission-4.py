class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        s1 = {}
        s2 = {}

        for c in s:
            if c not in s1:
                s1[c] = 0
            else:
                s1[c] += 1
        
        for c2 in t:
            if c2 not in s2:
                s2[c2] = 0
            else:
                s2[c2] += 1
        

        return s1==s2
