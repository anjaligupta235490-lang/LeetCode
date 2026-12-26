class Solution(object):
    def partition(self, s):
        """
        :type s: str
        :rtype: List[List[str]]
        """
        ans = []
        def fun(i, ds):
            if i == len(s):
                ans.append(ds[:])
                return
            
            for j in range(i, len(s)):
                sub = s[i:j+1]
                if sub == sub[::-1]:
                    ds.append(sub)
                    fun(j + 1, ds)
                    ds.pop()
                   
           
        fun(0, [])
        return ans
           
        