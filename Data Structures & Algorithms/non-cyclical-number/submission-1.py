class Solution:
    def isHappy(self, n: int) -> bool:
        slow, fast = n, self.sumofSquares(n)
        power = lam = 1
        while slow != fast:
            if power == lam:
                slow = fast
                power *= 2
                lam = 0
            fast = self.sumofSquares(fast)
            lam += 1
        return True if fast == 1 else False
            
    
    def sumofSquares(self, n):
        output = 0
        while n:
            digit = n % 10
            digit = digit ** 2
            output += digit
            n = n // 10
        return output