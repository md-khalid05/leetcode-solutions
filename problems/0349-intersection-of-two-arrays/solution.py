class Solution(object):
    def intersection(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        l=[]
        d={}
        for i in nums1:
            if i in d.keys():
                d[i] += 1
            else:
                d[i] = 1
        for i in d:
            if i in nums2:
                l.append(i)
        return l
