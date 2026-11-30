class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = [(-(x*x + y*y),x,y) for x, y in points]
        heapq.heapify(heap)
        while len(heap) > k:
            heapq.heappop(heap)
        return [[x,y] for _,x,y in heap]
