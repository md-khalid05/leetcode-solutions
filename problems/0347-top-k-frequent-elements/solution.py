class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        n = len(nums)
        for i in range(n):
            freq[nums[i]] = freq.get(nums[i],0)+1
        
        bucket = [[] for _ in range(n+1)]

        for num,count in freq.items():
            bucket[count].append(num)
        
        answer = []

        for frequency in range(n, 0, -1):
            for num in bucket[frequency]:
                answer.append(num)

                if len(answer) == k:
                    return answer

        return answer




        
