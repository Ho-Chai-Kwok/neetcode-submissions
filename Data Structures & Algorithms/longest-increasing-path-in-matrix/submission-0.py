class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows, cols = len(matrix), len(matrix[0])
        memo = {} 

        def dfs(i,j):
            if (i,j) in memo:
                return memo[(i,j)]
            best = 1
            for plus_i, plus_j in (1,0),(0,1),(0,-1),(-1,0):
                new_i, new_j = i + plus_i, j + plus_j
                if 0 <= new_i < rows and 0 <= new_j < cols and matrix[new_i][new_j] > matrix[i][j]:
                    best = max(best, 1 + dfs(new_i,new_j))
            memo[i,j] = best
            return memo[i,j]
        return max(dfs(i,j) for i in range (rows) for j in range (cols))
        
    