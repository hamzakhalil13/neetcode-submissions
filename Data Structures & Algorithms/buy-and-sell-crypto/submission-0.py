class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #need a maximum value
        #if difference less than 0 maximum stays at 0
        #return the maximum profit 
        #need a loop to go through the array
        #first num is buy second is sell

        max = 0

        for i in range(len(prices)):
            for j in range(i+1,len(prices)):
                diff = prices[j] - prices[i]
                if diff > 0 and diff>max:
                    max =diff
        
        return max

                    
                

