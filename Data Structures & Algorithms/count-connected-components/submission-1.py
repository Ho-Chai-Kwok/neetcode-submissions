class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()
        adj = [[] for i in range (n)]
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)

        def dfs(cur):
            if cur in visited:
                return False
            visited.add(cur)
            for a in adj[cur]:
                dfs(a)
        res = 0
        for i in range(n):
            if i not in visited:
                dfs(i)
                res += 1
        return res

        