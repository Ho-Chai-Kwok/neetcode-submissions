class Solution:
    def rob(self, nums: List[int]) -> int:
        ways = [0] * len(nums)
        ways[0] = nums[0]
        if len(nums) >= 2:
            ways[1] = nums[1]
        if len(nums) >= 3:
            ways[2] = nums[2] + ways[0]
        for i in range (3, len(nums)):
            ways[i] = nums[i] + max(ways[i-2],ways[i-3])
        return max(ways)
        
        