class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums :
            return 0
        nums.sort()

        longestConsec = 0
        s = set(nums)


        for i in s:
            if i - 1 not in s:
                longest = 0
                while i + longest in s:
                    longest +=1
                longestConsec = max(longest, longestConsec)
        
        return longestConsec
            


 
        