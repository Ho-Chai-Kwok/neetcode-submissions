class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        visited = set()
        rows = len(grid)
        # time,point
        heap = [(grid[0][0],0,0)]
        while heap:
            time, r,c = heapq.heappop(heap)
            if (r,c) in visited:
                continue
            visited.add((r,c))
            if [r,c]== [rows-1,rows-1]:
                return time
            for new_r, new_c in (r+1,c), (r,c+1),(r-1,c),(r,c-1):
                if new_r < 0 or new_r >= rows or new_c < 0 or new_c >= rows or (new_r,new_c) in visited:
                    continue
                nxt = max(time,grid[new_r][new_c])
                heapq.heappush(heap,(nxt,new_r,new_c))
        
