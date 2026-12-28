class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [0] * len(nums)
        prod= 1
        count = 0


        for n in nums:
            if n:
                prod *= n
            else:
                count +=1
        
        if count > 1:
            return res
        
        for i,n in enumerate(nums):
            if count >= 1:
                if n:
                    res[i] = 0
                else:
                    res[i] = prod

            else:
                res[i] = prod//n   

        
        return res


 