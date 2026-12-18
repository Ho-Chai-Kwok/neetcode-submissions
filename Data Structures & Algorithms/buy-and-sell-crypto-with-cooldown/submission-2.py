class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}
        def dfs(i, canBuy):
            if i >=len(prices):
                return 0
            if (i,canBuy) in memo:
                return memo[(i, canBuy)]

            cooldown = dfs(i+1, canBuy)
            if canBuy:
                buy = dfs(i+1, not canBuy) - prices[i]
                memo[(i,canBuy)] = max(buy, cooldown)
            else:
                sell = dfs(i+2, not canBuy ) + prices[i]
                memo[(i,canBuy)] = max(sell,cooldown)
            return memo[(i,canBuy)]



        return dfs(0, True)