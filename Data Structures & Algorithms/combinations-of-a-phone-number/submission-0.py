class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        letterMap = {
            "2" : "abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz"
        }
        res= []
        def backtrack(i,string):
            if i == len(digits):
                res.append(string)
                return
            letters = letterMap[digits[i]]
            for letter in letters:
                string += letter
                backtrack(i+1,string)
                string = string[:-1]

        
        backtrack(0,"")
        return res