class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        phone = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        result = []
        def fun(index, string):
            if index == len(digits):
                result.append(string)
                return 
            digit = digits[index]
            letters = phone[digit]
            for letter in letters:
                fun(index + 1, string + letter)
            
        fun(0, "")
        return result


        