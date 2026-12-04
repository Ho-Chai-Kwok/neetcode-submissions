class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        visited = set()
        edgeMap = {i : [] for i in range(n)}
        used = set()
        for a,b in edges:
            edgeMap[b].append(a)
            edgeMap[a].append(b)

        def dfs(node):
            if node in visited:
                return False
            visited.add(node)
            for dest in edgeMap[node]:
                if (node,dest) in used or (dest,node) in used:
                    continue
                used.add((node,dest))
                if not dfs(dest):
                    return False
        
            return True
        return dfs(0) and len(visited) == n
        