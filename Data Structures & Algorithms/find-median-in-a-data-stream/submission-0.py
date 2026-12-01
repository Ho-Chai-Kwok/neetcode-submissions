class MedianFinder:

    def __init__(self):
        
        self.small = []
        self.large = []
        

    def addNum(self, num: int) -> None:
        # Max Heap stores +value, we want the smallest of top section
        # Min Heap stores -value, we want the largest of bottom section
        if self.large and num > self.large[0]:
            heapq.heappush(self.large,num)
        else:
            heapq.heappush(self.small, -1 * num)
        # Switch one value from the part with larger size to smallest
        if len(self.large) > len(self.small) +1:
            val = heapq.heappop(self.large) * -1
            heapq.heappush(self.small,val)
        if len(self.small) > len(self.large) +1:
            val = heapq.heappop(self.small) * -1
            heapq.heappush(self.large,val)
        
    def findMedian(self) -> float:
        # Answer on small side, * -1 to get original value
        if len(self.small) > len(self.large):
            return self.small[0] * -1
        # Answer on large side, return value
        elif len(self.large) > len(self.small):
            return self.large[0]
        # Median is considered both side
        else:
            return (self.small[0] * -1 + self.large[0])/2
        
        
        