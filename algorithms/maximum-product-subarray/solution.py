class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        curr_max = nums[0]
        curr_min = nums[0]
        ans = curr_max
        for i in range(1, len(nums)):
            old_max = curr_max
            old_min = curr_min
            curr_max = max(nums[i], nums[i]*old_min, nums[i]*old_max)
            curr_min = min(nums[i], nums[i]*old_min, nums[i]*old_max)
            ans = max(ans, curr_max, curr_min)
        return ans

