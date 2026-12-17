class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        Map = {i:[] for i in range(n)}

        for n1,n2 in edges:
            Map[n1].append(n2)
            Map[n2].append(n1)
        
        visit = set()

        def dfs(node, prevNode):
            if node in visit:
                return False
            
            visit.add(node)
            for j in Map[node]:
                if j == prevNode:
                    continue
                if not dfs(j,node):
                    return False
            return True
        
        return dfs(0,-1) and n == len(visit)