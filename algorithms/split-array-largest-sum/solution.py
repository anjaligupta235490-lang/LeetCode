class Solution(object):
    def splitArray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        def isPossible(nums,mid):
            count = 1
            tempSum = 0
            for num in nums:
                if (tempSum + num) <= mid:
                    tempSum += num
                else:
                    count += 1
                    tempSum = num
                

            return count
                

        low = max(nums)
        high = sum(nums)
        while low <= high:
            mid = (low + high)//2
            count = isPossible(nums, mid) # number of subarray possible if max sum is mid
            if count <= k:
                high = mid - 1
            else:
                low = mid + 1
        return low

        

        
        