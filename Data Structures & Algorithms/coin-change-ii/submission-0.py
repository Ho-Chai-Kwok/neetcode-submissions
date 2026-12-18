class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        ways = {0 : 0}
        def dfs(i,left):
            if left == 0:
                return 1
            if left < 0 or i >= len(coins) :
                return 0
            if (i,left) in ways:
                return ways[(i,left)]
           
            get = dfs(i,left-coins[i])
            skip = dfs(i+1,left)

            
            ways[(i,left)] = get + skip
            return ways[(i,left)]
                    

        return dfs(0,amount)
