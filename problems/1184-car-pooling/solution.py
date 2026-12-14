class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        n = 1001
        res = [0] * n
        for x, i, j in trips:        
            res[i] += x
            res[j] -= x
        for k in range(1, n):
            res[k] += res[k - 1]
        mx_capacity = max(res)

        if mx_capacity > capacity:
            return False
        return True


        
