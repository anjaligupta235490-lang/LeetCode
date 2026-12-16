class Solution(object):
    def reverseString(self, s):
        
        def reverseS(left, right):
            if left >= right:
                return
            s[left], s[right] = s[right], s[left]
            reverseS(left + 1, right - 1)
        reverseS(0, len(s) - 1)  
    


        