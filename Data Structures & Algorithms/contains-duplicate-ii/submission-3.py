class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        sub = set()
        l=0
        for r in range(len(nums)):

            if r-l >k:
                sub.remove(nums[l])
                l+=1
            
            if nums[r] in sub:
                return True
            sub.add(nums[r])
        
        return False