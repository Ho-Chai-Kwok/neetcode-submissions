class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        a_max = 0
        b_max = 0
        c_max = 0
        for a,b,c in triplets:
            if a > target[0] or b > target[1] or c > target[2]:
                continue
            a_max = max(a_max,a)
            b_max = max(b_max,b)
            c_max = max(c_max,c)
        return [a_max,b_max, c_max] == target

            
        