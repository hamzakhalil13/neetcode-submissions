class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        group = {}

        for word in  strs:
            sortS = ''.join(sorted(word))

            if sortS not in group:
                group[sortS]= []

            group[sortS].append(word)

        return list(group.values()) 
            
            


