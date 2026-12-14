class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = collections.defaultdict(list)
        for start, end in sorted(tickets)[::-1]:
            graph[start].append(end)

        res = []
        
        def dfs(cur):
            while graph[cur]:
                dest = graph[cur].pop()
                dfs(dest)
            res.append(cur)
            

            
            

            
        
        dfs("JFK")
        return res[::-1]
    