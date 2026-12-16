class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        visited = set()
        dq = deque([(0,0)])
        while dq:
            for i in range (len(dq)):
                num_coins, total = dq.popleft()
                if total == amount:
                    return num_coins
                for i in range (len(coins)):
                    new = total + coins[i]
                    if new in visited or new > amount:
                        continue
                    else:
                        visited.add (new)
                        dq.append((num_coins+1,new))
        return -1
        