class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        curr_max = nums[0]
        curr_min = nums[0]
        ans = nums[0]
        for i in range(1, len(nums)):
            if nums[i] < 0:
                curr_max, curr_min = curr_min, curr_max
           
            curr_max = max(nums[i], nums[i]*curr_max)
            curr_min = min(nums[i], nums[i]*curr_min)
            ans = max(ans, curr_max)
        return ans

