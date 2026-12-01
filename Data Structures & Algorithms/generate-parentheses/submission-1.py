class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res= []
        def backtrack(openB,closeB,string):
            if len(string) == n * 2:
                res.append(string)
                return
            if openB < n:
                backtrack(openB+1,closeB,string + "(")
            if closeB < openB:
                backtrack(openB, closeB + 1, string + ")")


        backtrack(0,0,"")
        return res
        
    