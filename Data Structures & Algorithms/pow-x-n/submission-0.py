class Solution:
    def myPow(self, x: float, n: int) -> float:
        if x == 0:
            return 0
        if n == 0:
            return 1
        total = 1
        power = abs(n)
        while power:
            if power & 1:
                total *= x
            x *= x
            power >>= 1
        return total if n >= 0 else 1/total


        