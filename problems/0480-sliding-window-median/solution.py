class Solution:
    def medianSlidingWindow(self, nums: list[int], k: int) -> list[float]:
        med = []
        temp = []
        left = 0

        for right in range(len(nums)):
            
            temp.append(nums[right])

            window_size = right - left + 1
            if window_size == k:
                temp.sort()
                n = k
                mid = n // 2
                median = 0
                if k % 2 == 0:
                    median = (temp[mid - 1]+temp[mid])/2
                else:
                    median = temp[mid]

                med.append(median)

                temp.remove(nums[left])
                left += 1        

        return med
