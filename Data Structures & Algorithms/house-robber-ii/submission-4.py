class Solution:  
    def rob(self, nums: List[int]) -> int:
        return max(nums[0], self.helper(nums[1:]), self.helper(nums[:-1]))
    def helper (self, nums):
        memo = {}
        def best(i):
            if i >= len(nums):
                return 0
            if i in memo:
                return memo[i]
            memo[i] = max(best(i+1), best(i+2) + nums[i])
            return memo[i]
        return best(0)
        