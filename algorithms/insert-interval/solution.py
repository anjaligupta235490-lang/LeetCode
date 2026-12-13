class Solution(object):
    def eraseOverlapIntervals(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        count = 0
        intervals.sort(key=lambda x : x[1])
        n = len(intervals)
        i = 1
        end = intervals[0][1]
        while i < n:
            if intervals[i][0] < end:
                count += 1
                
            else:
                end = intervals[i][1]
            i += 1
        return count

        