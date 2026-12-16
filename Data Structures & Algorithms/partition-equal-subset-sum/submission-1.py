class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False

        half = sum(nums) // 2
        seen = [False] * (half+1)
        seen[0] = True
        for num in nums:
            for i in range (half-num,-1,-1):
                if seen[i]:
                    seen[i+num] = True
        
        return seen[-1]
        