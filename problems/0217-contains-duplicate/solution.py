class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """

        freq = {}

        n = len(nums)

        for i in range(n):
            freq[nums[i]] = freq.get(nums[i], 0) + 1
        
        for j in freq:
            if freq[j] >= 2:
                return True
        return False
        
