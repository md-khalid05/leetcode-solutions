class Solution(object):
    def sumOfUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        d={}
        for i in nums:
            if i in d.keys():
                d[i] += 1
            else:
                d[i]=1
        Sum=0
        for i in d:
            if d[i] == 1:
                Sum += i
        return Sum
