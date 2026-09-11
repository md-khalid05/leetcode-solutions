class Solution:
    def isPossible(self,nums,k,alloc):
        student_count = 1
        current_pages = 0

        for i in nums:
            if current_pages+i <= alloc:
                current_pages += i
            else:
                student_count += 1
                current_pages = i

                if student_count > k:
                    return False

        return True
        
    def splitArray(self, nums: List[int], k: int) -> int:
        if(len(nums) < k):
            return -1

        low = max(nums)
        high = sum(nums)
        ans = high

        while low <= high:
            mid = low+(high-low)//2
            if self.isPossible(nums,k,mid):
                ans = mid
                high = mid-1
            else:
                low = mid+1

        return ans


        
