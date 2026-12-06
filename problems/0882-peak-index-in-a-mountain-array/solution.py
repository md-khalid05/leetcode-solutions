class Solution:
    def peakIndexInMountainArray(self, nums: list[int]) -> int:

        n = len(nums)

        low = 0
        high = n - 1

        while low <= high:
            mid = low + (high - low) // 2

            if nums[mid] > nums[mid - 1] and  nums[mid] > nums[mid + 1]:
                return mid
            else:
                if nums[mid + 1] > nums[mid]:
                    low = mid + 1
                else:
                    high = mid - 1
                
        
