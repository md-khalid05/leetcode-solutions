class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        j = 0
        k = len(numbers) - 1
        while j < k:
            ans = numbers[j] + numbers[k]

            if ans == target:
                return [j + 1, k + 1]
            
            elif ans > target:
                k -= 1
            else:
                j += 1
                
          
            
        
