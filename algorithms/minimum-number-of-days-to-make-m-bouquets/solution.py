class Solution(object):
    def minDays(self, bloomDay, m, k):
        """
        :type bloomDay: List[int]
        :type m: int
        :type k: int
        :rtype: int
        """
        if m*k > len(bloomDay):
            return -1
        low = min(bloomDay)
        high = max(bloomDay)
        ans = -1
        while low <= high:
            mid = (low + high)//2
            count = 0
            bouquets = 0
            for i in range(len(bloomDay)):
                if bloomDay[i] <= mid:
                    count += 1
                    if count == k:
                        bouquets += 1
                        count = 0
                else:
                    count = 0
            if bouquets >= m:
                ans = mid
                high = mid - 1

            else:
                low = mid + 1

        return ans



       
        

        