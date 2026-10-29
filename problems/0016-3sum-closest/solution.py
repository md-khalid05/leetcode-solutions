class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        n = len(nums)

        closest_sum = nums[0] + nums[1] + nums[2]

        for i in range(n - 2):
            j = i + 1
            k = n - 1

            while j < k:
                current_sum = nums[i] + nums[j] + nums[k]

                if abs(target - current_sum) < abs(target - closest_sum):
                    closest_sum = current_sum

                if current_sum < target:
                    j += 1
                elif current_sum > target:
                    k -= 1
                else:
                    return current_sum

        return closest_sum
        
