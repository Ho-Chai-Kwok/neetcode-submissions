class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        used = [False] * len(nums)
        res = []
        def backtrack(used,arr):
            if len(arr) == len(nums):
                res.append(arr[:])
            for i in range (len(used)):
                if used[i]:
                    continue
                used[i] = True
                arr.append(nums[i])
                backtrack(used, arr)
                used[i] = False
                arr.pop()

        backtrack(used,[])
        return res