class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        res = []

        for i in range(len(nums)-1,-1,-1):
            if nums[i] in res:
                continue
            
            if k > 0:
                res.append(nums[i])
                k -=1
        
        return res

                

