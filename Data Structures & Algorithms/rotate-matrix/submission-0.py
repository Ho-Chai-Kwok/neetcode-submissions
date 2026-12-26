class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix[0])
        for i in range (n):
            for j in range (n // 2):
                matrix[j][i], matrix[n-1-j][i] = matrix[n-1-j][i], matrix[j][i]
        for i in range (n):
            for j in range (i,n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        