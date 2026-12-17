class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if len(nums) == 1 and target == nums[0]:
            return 0
        mid = (len(nums)-1)//2
        i = mid
        while i>0 and i < len(nums):
            if target == nums[i]:
                return i
            if target > nums[mid]:
                i += 1
            elif target <nums[mid]:
                i -=1
             
        return -1    

        