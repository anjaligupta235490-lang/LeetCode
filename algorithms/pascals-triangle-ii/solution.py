class Solution(object):
    def subsetsWithDup(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        res = []
        def fun(ind, ds):
            res.append(ds[:])
            
            for i in range(ind, len(nums)):
                if i != ind and nums[i] == nums[i-1]:
                    continue
                ds.append(nums[i])
                fun(i+1, ds)
                ds.pop()
        fun(0, [])
        return res
                
                


        