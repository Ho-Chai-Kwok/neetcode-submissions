class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        adj = [[] for _ in range (n+1)]
        visit = set()
        def dfs(node, pre):
            if node in visit:
                return True
            visit.add(node)
            for nei in adj[node]:
                if nei == pre:
                    continue
                if dfs(nei,node):
                    return True
            return False

        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
            visit = set()
            if dfs(a,-1):
                return [a,b]
        return []
        