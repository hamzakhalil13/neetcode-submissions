class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #given a list we need to return the most frequent one based on k
        #have a map with key being values in list
        #values = count of ocurrence we continue to increment 
        #map of all values in list with their num of occurence
        #we need the highest values returned 
        #loop through the values and add the largest based on k
        #we want to return the element

        m = {}
        maximum = 0
        res = []
        for n in nums:
            if n in m:
                m[n] += 1
            else:
                m[n]= 1

        for i in range(k):
            maximum = max(m.values())
            for key in m:
                if m[key] == maximum:
                    res.append(key)
                    del [m[key]]
                    break
        
        return res

                

