class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # 0 - 12 
        dp = [float("inf")] * (amount+1)
        dp[0] = 0
        for i in range (1,amount+1):
            for coin in coins:
                if coin <= i:
                    coins_needed = 1 + dp[i-coin]
                    dp[i] = min(dp[i], coins_needed)
        return dp[amount] if dp[amount] != (float("inf")) else -1


        