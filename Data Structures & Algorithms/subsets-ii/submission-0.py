class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res =[]
        def backtrack(start,arr):
            res.append(arr[:])
            for i in range (start,len(nums)):
                if i > start and nums[i] == nums[i-1]:
                    continue
                arr.append(nums[i])
                backtrack(i+1,arr)
                arr.pop()
        backtrack(0,[])
        return list(res)