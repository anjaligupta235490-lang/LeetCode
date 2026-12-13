class Solution(object):
    def insert(self, intervals, newInterval):
        """
        :type intervals: List[List[int]]
        :type newInterval: List[int]
        :rtype: List[List[int]]
        """
        # low = 0
        # high = len(intervals)-1
        # while low <= high:
        #     mid = (low + high)//2
        #     if intervals[mid][0] < newInterval[0]:
        #         low = mid + 1
        #     else:
        #         high = mid - 1
        # intervals.insert(low, newInterval)
        # result = [intervals[0]]
        # i = 1
        # while i < len(intervals):
        #     if intervals[i][0] <= result[-1][1]:
        #         result[-1][0] = min(result[-1][0], intervals[i][0])
        #         result[-1][1] = max(result[-1][1], intervals[i][1])
        #     else:
        #         result.append(intervals[i])
        #     i += 1
        # return result
        n = len(intervals)
        i = 0
        result = []
        while i < n and intervals[i][1] < newInterval[0]:
            result.append(intervals[i])
            i += 1
        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(intervals[i][0], newInterval[0])
            newInterval[1] = max(intervals[i][1], newInterval[1])
            i += 1
        result.append(newInterval)
        while i < n:
            result.append(intervals[i])
            i += 1
        return result


           