class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        sub = set()
        l=0
        r=1

        while r<len(nums):
            if nums[l]== nums[r] and (r-l) <= k:
                return True
            
            if nums[r] not in sub:
                sub.add(nums[r])
                r+=1
            else:
                l=r 
                r+=1
        
        return False
        