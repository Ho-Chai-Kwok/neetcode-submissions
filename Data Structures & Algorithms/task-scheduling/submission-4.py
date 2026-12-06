class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        c = Counter(tasks).values()
        maxf = max(c)
        num_max = 0
        for val in c:
            if val == maxf:
                num_max += 1
        return max(len(tasks),(maxf-1) * (n+1) + num_max)