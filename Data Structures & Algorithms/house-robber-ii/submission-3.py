class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0],self.helper(nums[1:]), self.helper(nums[:-1]))
    
    def helper(self, nums):
        prev1,prev2 = 0,0
        for i in range (len(nums)):
            prev2,prev1 = prev1, max(prev1, prev2 + nums[i])
        return prev1