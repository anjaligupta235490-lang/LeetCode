class Solution(object):
    def findKthPositive(self, arr, k):
        """
        :type arr: List[int]
        :type k: int
        :rtype: int
        """
        missing = []
        n = arr[len(arr)-1]
        for i in range(1,n+k+1):
            if i not in arr:
                missing.append(i)
            if len(missing) == k:
                return missing[k-1]


        