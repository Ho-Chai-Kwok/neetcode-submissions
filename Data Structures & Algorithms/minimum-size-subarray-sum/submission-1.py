class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        s = 0
        l = 0
        best = float("inf")
        for r in range (len(nums)):
            s += nums[r]
            
            while s >= target:
                best = min(best, r-l+1)
                s -= nums[l]
                l += 1
                    
        return best if best != float("inf") else 0
                    


        