class Solution:
    def isPossible(self,weights,days,mid):
        day = 1
        current_count = 0

        for i in weights:
            if current_count + i <= mid:
                current_count += i
            else:
                day += 1
                current_count = i
                if day > days:
                    return False
        return True


    def shipWithinDays(self, weights: List[int], days: int) -> int:
        if (len(weights) < days):
            return -1
        
        low = max(weights)
        high = sum(weights)
        ans = high

        while(low <= high):
            mid = low + (high - low) // 2

            if self.isPossible(weights,days,mid):
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        return ans
        
