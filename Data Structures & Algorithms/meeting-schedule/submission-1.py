"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals:
            return True
        sort = []
        for interval in intervals:
            sort.append([interval.start, interval.end])
        sort.sort()
        prevend = sort[0][1]
        for start, end in sort[1:]:
            if start < prevend:
                return False
            else:
                prevend = end
        return True

