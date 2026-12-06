class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # Do we want to pick this as last spot
        # -1 0 -1 3
        if sum(gas) < sum(cost):
            return -1
        total = 0
        res = 0
        for i in range (len(gas)):
            total += (gas[i] - cost[i])
            if total < 0:
                total = 0
                res = i+ 1
        return res

            