class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums :
            return 0
        nums.sort()

        longestConsec = 1
        s = set(nums)


        for i in s:
            longest = 1
            while i-1 in s:
                longest +=1
            longestConsec = max(longest, longestConsec)
            # if i - 1 in s:
            #     longest += 1
            # else:
            #     longest = 1
            
            # longestConsec = max(longest, longestConsec)
        
        return longestConsec
            


 
        