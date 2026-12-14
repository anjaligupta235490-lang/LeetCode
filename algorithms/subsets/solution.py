class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        result = []
       
        def fun(open, close, string):
            if close == n and open == n:
                result.append(string)
                return

            if open < n:
                fun(open + 1, close, string + "(")

            if close < open:
                fun(open, close + 1, string + ")")
           
        fun(0, 0, "")
        return result
           