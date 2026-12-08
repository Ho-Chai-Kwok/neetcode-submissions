class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = [i for i in range (len(edges)+1)]

        def find (x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]

            return x
        
        for a,b in edges:
            if find(a) == find(b):
                return [a,b]
            parent[find(a)] = find(b)
     
