class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        # nums1.sort()
        # nums2.sort()
        n = min(len(nums1),len(nums2))

        x = nums1 if len(nums1) > len(nums2) else nums2
        y = nums1 if len(nums1) <= len(nums2) else nums2
        res = []
        for i in range(n):
            if y[i] in x:
                res.append(y[i])
                x.remove(y[i])
        return res

