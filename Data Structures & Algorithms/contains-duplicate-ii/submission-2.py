class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        count ={}

        for n in nums:
            count[n] = count.get(n,0) + 1
        
        duplicate = max(count,key=count.get)

        l=0
        r=1
        count = 0

        while r<len(nums):
            if nums[l]!= duplicate:
                l+=1
            if nums[r] != duplicate:
                r+=1
            if r-l<=k and nums[l] == nums[r]:
                return True
            count +=1
            if count == len(nums):
                break

        return False
