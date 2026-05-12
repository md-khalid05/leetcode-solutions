class Solution(object):
    def mostFrequentEven(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        d = {}

        for num in nums:
            if num % 2 == 0:
                d[num] = d.get(num, 0) + 1

        max_count = 0
        value = -1

        for num in d:

            if d[num] > max_count:
                max_count = d[num]
                value = num

            elif d[num] == max_count and num < value:
                value = num

        return value      
