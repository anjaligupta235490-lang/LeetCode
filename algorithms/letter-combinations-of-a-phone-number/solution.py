class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        result = []
        n = len(nums)
        for num in range(0, 2**n):
            sub = []
            for i in range(n):
                if num & (1 << i):
                    sub.append(nums[i])
            result.append(sub)
        return result

        