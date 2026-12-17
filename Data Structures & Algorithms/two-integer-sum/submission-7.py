class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
         res = []
         for i in range(len(nums)):
           
            for j in range(i+1,len(nums)):
                ad = nums[i] + nums[j]
                if ad == target:
                    res.append(i)
                    res.append(j)
                    return res


         
            

           
    