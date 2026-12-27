"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        sorted_intervals = sorted(intervals, key = lambda x: x.start)
        for meeting, interval in enumerate(sorted_intervals[1:]):
            if interval.start < sorted_intervals[meeting].end:
                return False
        return True