class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        threshold = len(nums)//3
        result = []
        for num, count in freq.items():
            if count > threshold:
                result.append(num)
        return result

        