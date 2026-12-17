class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
         res = []
         for i in range(len(nums)):
            j= i+1
            for j in range(len(nums)):
                ad = nums[i] + nums[j]
                if ad == target:
                    res.append(i)
                    res.append(j)
                    return res


         
            

           
    