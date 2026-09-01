class Solution:
    def countPrimes(self, n: int) -> int:

        primes = [True] * n
        count = 0

        for i in range(2,int(n ** 0.5)+1):
            if primes[i]:
                for j in range(i*i,n,i):
                    primes[j] = False
        
        
        return sum(primes[2:])
