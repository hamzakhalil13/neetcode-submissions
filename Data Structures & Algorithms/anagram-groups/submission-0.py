class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #res always a nested list 
        #provided with a list of strings identify the anagram
        # then they must be grouped together
        #loop through the list 
        #with each loop we have a nested loop for each string in the list 
        #we add the values of the string into a nested map 
        #we then compare it to any existent similar key and put them in a list together

        map = {}
        
        for s in strs:
            sortedStr = ''.join(sorted(s))

            if sortedStr not in map:
                map[sortedStr] = []
            
            map[sortedStr].append(s)

        return list(map.values())
        