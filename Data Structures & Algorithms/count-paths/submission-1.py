class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        """
        0 1 1 
        1 2 3
        1 3 6

        0 1 1 1 1 1
        1 2 3 4 5 6 
        1 3 6 10 15
        """

        grid = [[0] * n for _ in range (m)]
        for i in range (m):
            for j in range (n):
                if i ==0 and j ==0:
                    continue
                if i == 0 or j == 0:
                    grid[i][j] = 1
                    continue
                grid[i][j] = grid[i][j-1] + grid[i-1][j]

        return grid[m-1][n-1] if grid[m-1][n-1] > 0 else 1