class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        #naive method
        # res = []
        # for i in range(len(nums)):
        #     for j in range(i + 1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             res.append(i)
        #             res.append(j)
        # return res

        #using hashmap/ dictionary

        n = len(nums)
        freq = {}
     
        for j in range(n):
            search = target - nums[j]

            if search in freq:
                return [freq[search],j]
            
            freq[nums[j]] = j





       
              
    



