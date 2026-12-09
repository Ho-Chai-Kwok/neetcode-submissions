from collections import defaultdict
class Solution:
    def reorganizeString(self, s: str) -> str:
        count = defaultdict(int)
        for c in s:
            count[c] += 1
        # 5 - 3 needs to be at least 2
        max_count = max(count.values())
        if len(s)- max_count < max_count - 1:
            return ""
        heap = [(-value,a) for a,value in count.items()]  
        heapq.heapify(heap) 
        dq = deque()
        res = ""
        prev = None
        while heap:
        
            value,a = heapq.heappop(heap)
            res += a
            if prev:
                heapq.heappush(heap,prev)
                prev = None
            if value + 1 < 0:
                prev = (value +1, a)
        return res




        