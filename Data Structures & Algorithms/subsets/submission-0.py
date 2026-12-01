class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        
        def backtrack(start, array):
            res.append(array[:])
            for i in range (start, len(nums)):
                array.append(nums[i])
                backtrack(i+1, array )
                array.pop()
        
        backtrack(0, [])
        return res