class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #calculation most water height and width 
        #height min(two values)
        #width range btw these 2 values 
        #res = 0 
        #container = h*w
        #l = 0 and r= len-1
        #while l < r
        #for increment and decrement we want to compare both l and r and move these pieces
        #based on if one is greater than the other 
        #if we compare: left < right we want to increment left 
        #else we decrement right by 1
        #while we loop we also want to be calculating the size of the container 
        #and we want to keep store of the largest size as we go through the different options 
        #calculare first then do checks 

        #while l<r
        #height = min(nums[l], nums[r])
        #width = r - l
        #container = height * width 
        #res = max(res, container)
        #if heights l < r l++
        #else r -- 
        #resturn the result 

        res = 0
        l =0 
        r =len(heights) -1

        while l < r:
            height = min(heights[l], heights[r])
            width = r - l
            container = height * width 
            res = max(res, container)
            if heights[l] < heights[r]:
                l +=1
            else:
                r -=1
        return res
        