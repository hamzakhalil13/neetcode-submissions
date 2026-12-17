class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #we have a list and need to check if the list does not include unique values
        #create a set object
        #Well loop through the list 
        #before insertion well check if the value exists in the set
        #if it exists then we return true else false 
        #and if doesnt exist we just add the value to the set and repeat

        newList = set()

        for n in nums:
            if n in newList:
                return True
            else:
                newList.add(n)
        
        return False
