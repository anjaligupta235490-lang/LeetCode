class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """ 
        res = []
        def fun(index, target, ds):
            if index == len(candidates):
                if target == 0:
                    res.append(ds[:])
                return
            if candidates[index] <= target:
                ds.append(candidates[index])
                fun(index, target - candidates[index], ds)
                ds.pop()
            fun(index + 1, target, ds)
        fun(0, target, [])
        return res

            


        