class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res=[]

        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                for k in range (j+1, len(nums)):
                    zero = nums[i] + nums[j] + nums[k]
                    if zero == 0:
                        if sorted([nums[i],nums[j],nums[k]]) not in sorted(res):
                            res.append(sorted([nums[i],nums[j],nums[k]]))
        
        return res
                    
