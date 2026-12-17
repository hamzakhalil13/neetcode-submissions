class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        prefix  = 1

        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
            #[1,1,2,8]
        postfix = 1

        for i in range(len(nums)-1,-1,-1):
            res[i] *= postfix
            #[,24,12,8]
            
            postfix *= nums[i]
            #postfix = 1 , 6, 24,  48
        return res