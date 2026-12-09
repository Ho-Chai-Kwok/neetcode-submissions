class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        cur = 0
        res = 0
        count = {0:1}
        for n in nums:
            cur += n
            res += count.get(cur-k,0)
            count[cur]  = count.get(cur,0) + 1
        return res
        