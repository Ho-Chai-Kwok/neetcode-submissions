class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = [[] for i in range (n)]
        for de, ar, time in flights:
            adj[de].append((ar, time))

        dq = deque([(src,0,0)])
        minNode = [float("inf") for i in range (len(adj))]
        res = 0
        while dq:
            node, steps,cost = dq.popleft()
            if node == dst and steps <= k+1:
                res = min(res,cost) if res != 0 else cost
            if steps == k+1:
                continue
            for ar,time in adj[node]:
                if cost+time < minNode[ar]:
                    minNode[ar] = cost+time
                    dq.append((ar, steps+1, cost+time))
        return res if res != 0 else -1
            