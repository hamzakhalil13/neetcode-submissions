class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        res = []
        count = defaultdict()

        for n in nums:
            count[n] = count.get(n,0)+1
        
        #1:1, 2:2, 3:3
        

        for i in range(k):
            largestValue = max(count.values())
            for k,v in count.items():
                if v == largestValue:
                    res.append(k)
                    del count[k]
                    break
        
        return res

                

