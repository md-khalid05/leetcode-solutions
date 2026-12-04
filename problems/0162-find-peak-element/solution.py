class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        n = len(nums)
        low = 0
        high = n - 1

        while low <= high:
            mid = low + (high - low) // 2
            left = nums[mid - 1] if mid > 0 else float('-inf')
            right = nums[mid + 1] if mid < n - 1 else float('-inf')

            if nums[mid] > left and nums[mid] > right:
                return mid
            elif nums[mid] > left and nums[mid] < right:
                low = mid + 1
            else:
                high = mid - 1

        
