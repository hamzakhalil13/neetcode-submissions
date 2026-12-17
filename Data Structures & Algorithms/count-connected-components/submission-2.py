class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        Map = {i:[] for i in range(n)}

        for n1,n2 in edges:
            Map[n1].append(n2)
            Map[n2].append(n1)
        
        visit = set()

        def dfs(node):
            if node in visit:
                return 0
            
            visit.add(node)
            for i in Map[node]:
                dfs(i)
            return 1
        return sum(dfs(i) for i in range(n))