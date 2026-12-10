class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        c = Counter(tasks).values()
        max_f = max(c)
        max_f_count = 0
        for value in c:
            if value == max_f:
                max_f_count +=1
        return max(len(tasks),(max_f-1) * (n+1) + max_f_count)


        