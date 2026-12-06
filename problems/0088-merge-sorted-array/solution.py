class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        length = m + n
        j = 0
        for i in range(m, length):
            nums1[i] = nums2[j]
            j += 1
        
        nums1.sort()
        


