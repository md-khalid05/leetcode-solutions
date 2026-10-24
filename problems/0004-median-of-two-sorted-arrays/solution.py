class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        mr = []
        mr.extend(nums1)
        mr.extend(nums2)
        n = len(mr)
        mr.sort()
        mid = n // 2
        
        med = 0
        if n % 2 == 0:
            med = (mr[mid - 1] + mr[mid])/2
        else:
            med = mr[mid]
        return med
        
