class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights) , sum(weights)
        while l < r:
            mid = l + (r-l) // 2
            day = 0
            cur = 0
            for i in range (len(weights)):
                if cur + weights[i] > mid:
                    day += 1
                    cur = 0
                cur += weights[i]
            day += 1

            if day > days:
                l = mid + 1
            else:
                r = mid
        return l
        