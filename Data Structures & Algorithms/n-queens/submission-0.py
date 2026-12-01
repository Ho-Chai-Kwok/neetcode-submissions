class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        used = [False] * n
        res = []
        def backtrack(arr):
            if len(arr) == n:
                res.append(arr[:])
            
            row = len(arr)

            for i in range (n):
                if not used[i] and all(abs(row-r) != abs(i-c) for r,c in enumerate(arr)):
                    used[i] = True
                    arr.append(i)
                    backtrack(arr)
                    used[i] = False
                    arr.pop()


        
        backtrack([])
        return [["." * c + "Q" + "." * (n-c-1) for c in result] for result in res]
