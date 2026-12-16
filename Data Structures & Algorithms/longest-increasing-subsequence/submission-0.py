class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = [-1] * len(nums)
        def dfs(i):
            if memo[i] != -1:
                return memo[i]
            
            Lis = 1
            for j in range (i+1, len(nums)):
                if nums[j] > nums[i]:
                    Lis = max(Lis, 1 + dfs(j))
            
            memo[i] = Lis
            return Lis
            
            

        
        
        return max(dfs(i) for i in range (len(nums)))