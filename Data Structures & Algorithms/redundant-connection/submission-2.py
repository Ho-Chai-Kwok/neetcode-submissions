class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # 1,2,3,4
        adj = [[] for i in range (len(edges)+1)]
        
        def dfs(node, pre):
            if visited[node]:
                return True
            visited[node] = True
            for nei in adj[node]:
                if nei == pre:
                    continue
                if dfs(nei,node):
                    return True
            return False
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)
            visited = [False] * (len(edges)+1)
            if dfs(a,-1):
                return [a,b]
        return []

        