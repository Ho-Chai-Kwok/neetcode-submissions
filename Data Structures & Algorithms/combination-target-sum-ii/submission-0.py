class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        
        def backtrack(start,cur, total):
            if total == target:
                res.append(cur[:])
            for i in range (start,len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:
                    continue
                if total + candidates[i] > target:
                    return
                cur.append(candidates[i])
                backtrack(i+1,cur,total + candidates[i])
                cur.pop()
        
        backtrack(0,[],0)
        return res