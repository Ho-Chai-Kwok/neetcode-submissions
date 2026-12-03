from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        time = 0
        fresh = 0
        q = deque()
        rows,cols = len(grid), len(grid[0])
        for r in range (rows):
            for c in range (cols):
                if grid[r][c] == 2:
                    q.append((r,c))
                elif grid[r][c] ==1:
                    fresh += 1
        
        while q and fresh > 0:
            for i in range (len(q)):
                
                r,c = q.popleft()
                for nr, nc in (r+1,c), (r,c+1), (r-1,c), (r,c-1):
                    if nr >= 0 and nr < rows and nc>=0 and nc<cols and grid[nr][nc] == 1:
                        
                        grid[nr][nc] = 2
                        fresh -= 1
                        q.append((nr,nc))
            time += 1
        
        return time if fresh == 0 else -1 
