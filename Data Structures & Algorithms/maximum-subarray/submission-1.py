class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_so_far = nums[0]
        cur = 0
        for i in range (len(nums)):
            if cur < 0:
                cur = 0
            cur += nums[i]
            max_so_far = max(max_so_far, cur)
        return max_so_far
        