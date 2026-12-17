class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #need a maximum value
        #if difference less than 0 maximum stays at 0
        #return the maximum profit 
        #need a loop to go through the array
        #first num is buy second is sell
        #we want to do it with 2 pointers both starting at the beginning and going throug
        #l is biy and r is sell l start at 0 r start at 1
        # we want to apoint buy the lowest value so we add a check as we loop throigh the list to assign it lower value
        #if buy is greater then sell then we increment both values
        #then if buy less then sell we get res value and increment sell
        #if new sell is less then buy we want to move pointer there
        #if not then do regular calc and compare max btw res

        res = 0
        buy = 0
        sell = 1

        while sell < len(prices) :
            if prices[buy] > prices[sell]:
                buy +=1 
                sell +=1
                continue
            if sell < len(prices) and prices[buy] < prices[sell]:
                diff = prices[sell] - prices[buy]
                res = max(res, diff)
            if sell < len(prices) and prices[sell] < prices[buy]:
                buy = sell
                sell += 1
            sell+=1
        return res
            



        

    

                    
                

