class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()
        def backtrack(start,arr,total):
            if total == target:
                res.append(arr[:])
            for i in range (start,len(nums)):
                if total + nums[i] > target:
                    return
                arr.append(nums[i])
                backtrack(i, arr,total + nums[i])
                arr.pop()
            

        backtrack(0,[],0)
        return res