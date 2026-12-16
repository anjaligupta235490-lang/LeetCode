class Solution(object):
    def reverseString(self, s):
        left = 0
        right = len(s) - 1
        def reverseS(left, right):
            if left >= right:
                return
            s[left], s[right] = s[right], s[left]
            reverseS(left + 1, right - 1)
        reverseS(0, len(s) - 1)  
    


        