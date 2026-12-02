class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        prefix = [1] * n
        suffix = [1] * n
        ans = [1] * n
        pref = 1
        for i in range(n):
            prefix[i] = pref
            pref *= nums[i]
        
        suf = 1

        for j in range(n - 1, - 1, -1):
            suffix[j] = suf
            suf *= nums[j]

        for k in range(n):
            ans[k] = prefix[k] * suffix[k]

        return ans 
        
        
