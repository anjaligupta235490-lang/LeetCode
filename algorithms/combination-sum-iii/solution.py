class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        ans = []
        def fun(start, n, ds):
            if len(ds) == k:
                if n == 0:
                    ans.append(ds[:])
                    return
            for i in range(start, 10):
                if i > n:
                    break
               
                ds.append(i)
                fun(i + 1, n - i, ds)
                ds.pop()
        fun(1, n, [])
        return ans

                
        