from collections import defaultdict
class CountSquares:

    def __init__(self):
        self.ptsCount = defaultdict (lambda : defaultdict(int))

    def add(self, point: List[int]) -> None:
        self.ptsCount[point[0]][point[1]] += 1

    def count(self, point: List[int]) -> int:
        res = 0
        x1, y1 = point
        columns = self.ptsCount.get(x1, {})
        for y2, count in columns.items():
            side = y2 - y1
            if side == 0:
                continue
            
            x3 = x1 + side
            x4 = x1 - side
            for x in (x3, x4):
                count1 = self.ptsCount[x][y1]
                count2 = self.ptsCount[x][y2]
                res += count *count1 * count2
        return res
        
