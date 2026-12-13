class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Dijkstra
        visited = set()
        heap = [(0, k)]

        while heap:
            now, node = heapq.heappop(heap)
            if node in visited:
                continue
            visited.add(node)
            if len(visited) == n:
                return now
            for send, receive, time in times:
                if send == node and receive not in visited:
                    heapq.heappush(heap,(now+time, receive))
        return -1


            

        