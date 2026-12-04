class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        arr = [1] * len(nums)
        prefix = 1
        for i in range (len(arr)):
            arr[i] *= prefix
            prefix *= nums[i]
        suffix = 1
        for j in range (len(arr)-1,-1,-1):
            arr[j] *= suffix
            suffix *= nums[j]

        return arr
        