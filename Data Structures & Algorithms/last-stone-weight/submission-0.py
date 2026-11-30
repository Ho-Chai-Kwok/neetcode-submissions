class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if not stones:
            return 0
        heap = [-i for i in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            a,b = heapq.heappop(heap), heapq.heappop(heap)
            if -a > -b:
                heapq.heappush(heap, a-b)
        return -heap[0] if heap else 0

        