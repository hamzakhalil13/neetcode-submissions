class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 1:
            return 1
        res=0
        l=0
        r=1
        subSet = set()

        while r < len(s):
            if not subSet:
                subSet.add(s[l])
            
            
            if s[r] not in subSet:
                subSet.add(s[r])
                r +=1
            elif len(s) == 2 and s[r]!=s[l]:
                return 2
            else:
                res = max(res, len(subSet))
                l = r
                r +=1
                subSet.clear()
        return res        