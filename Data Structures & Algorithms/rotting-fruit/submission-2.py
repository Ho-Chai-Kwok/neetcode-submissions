class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        dq = deque()
        clean = 0
        for i in range (rows):
            for j in range (cols):
                if grid[i][j] == 2:
                    dq.append((i,j))
                if grid[i][j] == 1:
                    clean += 1
        time = 0
        dirr = [0,1,-1,0]
        dirc = [1,0,0,-1]
        while dq and clean > 0:

            for i in range (len(dq)):
                r,c = dq.popleft()
                for j in range (4):
                    nr = r + dirr[j]
                    nc = c + dirc[j]
                    if nr >= 0 and nr < rows and nc >= 0 and nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        dq.append((nr,nc))
                        clean -= 1
          
            time += 1
        return time if clean == 0 else -1



