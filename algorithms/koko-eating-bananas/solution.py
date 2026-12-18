class Solution(object):
    def findKthPositive(self, arr, k):
        """
        :type arr: List[int]
        :type k: int
        :rtype: int
        """
        # missing = []
        # n = arr[len(arr)-1]
        # for i in range(1,n+k+1):
        #     if i not in arr:
        #         missing.append(i)
        #     if len(missing) == k:
        #         return missing[k-1]
        low = 0
        high = len(arr)-1
        while low <= high:
            mid = (low + high)//2
            missing = arr[mid] - (mid+1)
            if missing < k:
                low =  mid + 1
            else:
                high = mid - 1
        return high + k + 1





        