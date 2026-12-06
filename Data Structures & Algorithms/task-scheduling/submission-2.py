class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        heap = [-count for count in Counter(tasks).values()]
        heapq.heapify(heap)
        dq = deque()
        time = 0
        while heap or dq:
            time += 1
            if heap:
                count = heapq.heappop(heap) + 1
                if count:
                    dq.append((count, time + n))
            if dq and dq[0][1] == time:
                heapq.heappush(heap,dq.popleft()[0])
        return time
        