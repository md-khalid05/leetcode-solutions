class Solution:
    def candy(self, ratings: list[int]) -> int:
        n = len(ratings)
        candies = [1] * n
        r = ratings

        for i in range(1, n):
            if r[i] > r[i - 1] :
                candies[i] = candies[i - 1] + 1
        for j in range(n - 2 , -1, -1):
            if r[j] > r[j + 1]:
                candies[j] = max(candies[j], candies[j + 1] + 1) 
        return sum(candies)

        
