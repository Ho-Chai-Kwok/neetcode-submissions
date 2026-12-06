class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        largest = [-i for i in nums]
        heapq.heapify(largest)
        for _ in range (k-1):
            heapq.heappop(largest)
        return -largest[0]
        