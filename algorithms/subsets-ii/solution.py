class Solution(object):
    def combinationSum2(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        # candidates.sort()
        # s = set()
        # def fun(index, target, ds):
        #     if index == len(candidates):
        #         if target == 0:
        #             s.add(tuple(ds))
        #         return
        #     if candidates[index] <= target:
        #         ds.append(candidates[index])
        #         fun(index + 1, target - candidates[index], ds)
        #         ds.pop()
        #     fun(index + 1, target, ds)
        # fun(0, target, [])
        # ans = []
        # for i in s:
        #     ans.append(list(i))

        # return ans

        candidates.sort()
        ans = []
        def fun(ind, target, ds, ans):
            if target == 0:
                ans.append(ds[:])
                return
            for i in range(ind, len(candidates)):
                if i > ind and candidates[i] == candidates[i-1]:
                    continue
                if candidates[i] > target:
                    break
                ds.append(candidates[i])
                fun(i+1, target - candidates[i], ds, ans)
                ds.pop()
        fun(0, target, [], ans)
        return ans
                


            




        