from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])
        INF = 2147483647
        q = deque()

        for r in range (rows):
            for c in range (cols):
                if grid[r][c] == 0:
                    q.append((r,c))
        
        while q:
            r,c = q.popleft()
            for nr, nc in (r+1,c), (r,c+1),(r-1,c), (r,c-1):
                if  (nr>=0 and nr<rows and nc>=0 and nc<cols) and grid[nr][nc] == INF:
                    grid[nr][nc] = grid[r][c] +1
                    q.append((nr,nc))
