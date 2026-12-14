class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        
        res = [0] * n

        for i , j, x in bookings:
            res[i - 1] += x

            if j < n:
                res[j] -= x
        for k in range(1, n):
            res[k] += res[k - 1]
        return res

