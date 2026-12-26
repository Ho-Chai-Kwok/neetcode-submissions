class Solution:
    def isHappy(self, n: int) -> bool:
        visited = set()
        s = str(n)
        while True:
            total = 0
            for c in s:
                total += int(c) * int(c)
            if total in visited:
                return False
            if total == 1:
                return True
            s = str(total)
            visited.add(total)