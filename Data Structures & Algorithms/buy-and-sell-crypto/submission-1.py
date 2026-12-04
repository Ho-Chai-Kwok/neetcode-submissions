class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_prof = 0
        minimum = float("inf")
        for p in prices:
            if p < minimum:
                minimum = p
            else:
                max_prof = max(max_prof, p-minimum)
        return max_prof 

        