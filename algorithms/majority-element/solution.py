class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count = 0
        ele = nums[0]
        for num in nums:
            if count == 0:
                count = 1
                ele = num
            elif num == ele:
                count += 1
            else:
                count -= 1
        count1 = 0
        for num in nums:
            if num == ele:
                count1 += 1
        if count1 > len(nums)//2:
            return ele
        return -1
