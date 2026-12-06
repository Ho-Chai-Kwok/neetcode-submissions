class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dis = [(x*x + y * y, x,y) for x,y in points]
        heapq.heapify(dis)
        res= []
        for _ in range (k):
            d,x,y= heapq.heappop(dis)
            res.append((x,y))
        return res
        