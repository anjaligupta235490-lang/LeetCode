class Solution(object):
    def shipWithinDays(self, weights, days):
        """
        :type weights: List[int]
        :type days: int
        :rtype: int
        """ 
        def findDays(weights, cap):
            days = 1
            load = 0
            for i in range(len(weights)):
                if (weights[i] + load) > cap:
                    days += 1
                    load = weights[i]

                else:
                    load += weights[i]
            return days
        low = max(weights)
        high = sum(weights)
        while low <= high:
            mid = (low + high)//2
            numberOfDays = findDays(weights, mid)
            if numberOfDays <= days:
                high = mid - 1
            else:
                low = mid + 1
        return low




        