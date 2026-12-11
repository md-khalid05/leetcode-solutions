class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        # n = len(fruits)
        # mx_len = 0
        # j = 0
        # mp = {}
        # for i in range(n):
        #     mp[fruits[i]] = mp.get(fruits[i],0) + 1
        #     while len(mp) > 2:
        #         mp[fruits[j]] -= 1
        #         if mp[fruits[j]] == 0:
        #             del mp[fruits[j]]

        #         j += 1
        #     mx_len = max(mx_len,i - j + 1)
        # return mx_len 








        n = len(fruits)
        freq = {}
        mx_len = 0

        left = 0

        for right in range(n):
            freq[fruits[right]] = freq.get(fruits[right], 0) + 1

            while len(freq) > 2:
                freq[fruits[left]] -= 1

                if freq[fruits[left]] == 0:
                    del freq[fruits[left]]
                
                left += 1
            
            mx_len = max(mx_len, right - left + 1)
        return mx_len








        
        
