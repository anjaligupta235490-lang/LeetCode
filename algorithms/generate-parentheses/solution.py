class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort()
        result = []
        current = intervals[0]
        for i in range(1, len(intervals)):
            next_interval = intervals[i]
            if next_interval[0] <= current[1]:
                current[1] = max(current[1], next_interval[1])
            else:
                result.append(current)
                current = next_interval
        result.append(current)
        return result

        