class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums :
            return 0
        nums.sort()
        longest = 1
        longestConsec = 1
        s = set()

        for n in nums:
            s.add(n)

        for i in s:
            if i - 1 in s:
                longest += 1
            else:
                longest = 1
            
            longestConsec = max(longest, longestConsec)
        
        return longestConsec
            


 
        