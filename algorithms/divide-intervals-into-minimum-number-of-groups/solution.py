class Solution(object):
    def minGroups(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        n = len(intervals)
        s = []
        e = []
        for i in range(n):
            s.append(intervals[i][0])
            e.append(intervals[i][1])
        s.sort()
        e.sort()
        j = 0
        i = 1
        ans = 1
        count = 1
        while i <n and j < n:
            if s[i] <= e[j]:
                count += 1
                i += 1
            else:
                count -= 1
                j += 1
            ans = max(ans, count)
        return ans


       
        
