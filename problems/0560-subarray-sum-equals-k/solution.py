class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = 0
        answer = 0

        seen = {0:1}

        for num in nums:
            prefix += num

            needed = prefix - k

            if needed in seen:
                answer += seen[needed]
            
            seen[prefix] = seen.get(prefix,0) + 1
        
        return answer
        
