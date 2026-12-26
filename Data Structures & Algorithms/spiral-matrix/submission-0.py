class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        result = []
        top, bottom, left, right = 0,len(matrix), 0,len(matrix[0])
        while top < bottom and left < right:
            for i in range (left, right):
                result.append(matrix[top][i])
            top += 1
            for j in range (top, bottom):
                result.append(matrix[j][right-1])
            right -= 1
            if not (left < right and top < bottom):
                break
            for k in range (right-1, left-1,-1):
                result.append(matrix[bottom-1][k])
            bottom -= 1
            for z in range (bottom-1, top-1, -1):
                result.append(matrix[z][left])   
            left += 1
        return result


        