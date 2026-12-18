class Solution(object):
    def minEatingSpeed(self, piles, h):
        """
        :type piles: List[int]
        :type h: int
        :rtype: int
        """
        low = 1    #unnessary calculation
        # low = (sum(piles) + h - 1)//h
        high = max(piles)
        while low <= high:
            mid = (low + high)//2
            d = 0
            for pile in piles:
                d += (pile + mid -1)// mid
                if d > h:
                    break
            if d <= h:
                high = mid - 1
            else:
                low = mid + 1
        return low



        
