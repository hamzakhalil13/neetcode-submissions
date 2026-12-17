class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       #go through map
       #store the result of diff as key and pos as value 
       #check if the key is present in nums and get that indice
        map = {}
        diff = 0
        res = []

        for i,n in enumerate(nums):
            diff = target - n
            if diff in map:
                res.append(map[diff])
                res.append(i)
                return res
            else:
                map[n] = i

        

           
    