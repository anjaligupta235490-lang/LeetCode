class Solution(object):
    def findPermutationDifference(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: int
        """
        # i = 0
        # j = 0
        # sum = 0
        # while i < len(s) and j < len(t):
        #     if s[i] == t[j]:
        #         sum += abs(i - j)
        #         i += 1
        #     else:
        #         j += 1
        # return sum
        pos_s = {}
        pos_t = {}
        for i in range(len(s)):
            ch_s = s[i]
            ch_t = t[i]
            if ch_s not in pos_s:
                pos_s[ch_s] = []
            if ch_t not in pos_t:
                pos_t[ch_t] = []
            pos_s[ch_s].append(i)
            pos_t[ch_t].append(i)
        ans = 0
        for ch in pos_s:
            for i in range(len(pos_s[ch])):
                ans += abs(pos_s[ch][i] - pos_t[ch][i])
        return ans
                
                
            
        