from collections import defaultdict
class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        prefixSum = 0
        ans = 0
        freq  = defaultdict(int)
        freq[0] = 1
        for i in nums:
            prefixSum += i
            need = prefixSum - k
            ans += freq[need]
            freq[prefixSum] += 1
        return ans

#         prefixSum = 0
#         ans = 0
#         freq = defaultdict(int)
#         freq[0] = 1
#         for i in nums:
#             prefixSum += i
#             need = prefixSum-k
#             ans += freq[need]
#             freq[prefixSum] += 1
#         return ans
        
