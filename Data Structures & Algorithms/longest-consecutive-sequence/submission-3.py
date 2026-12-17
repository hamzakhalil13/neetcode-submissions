class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        p = 1 
        count = 1
        nums.sort()
        while p < len(nums):
            while p < len(nums) and nums[p] == nums[p-1]:
                p +=1
            
            if p < len(nums)  and nums[p] - nums[p-1]== 1:
                count +=1

            p+=1
        
        return count
        