class Solution:
    def isPalindrome(self, s: str) -> bool:
        #we want to go through the string and remove any non-alpha
        # this would remove spaces and ?.$ characters
        clean = ""
        for c in s:
            if c.isalnum():
                clean += c.lower()
        cleanR = ''.join(reversed(clean))
        return clean == cleanR
        