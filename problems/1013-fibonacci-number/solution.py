class Solution:
    def fibHelper(self,n,fibSeries):
        if n == 0 or n == 1:
            return n
        
        if fibSeries[n] != -1:
            return fibSeries[n]
        
        x = self.fibHelper(n-1,fibSeries)
        y = self.fibHelper(n-2,fibSeries)

        fibSeries[n] = x + y

        return fibSeries[n]


    def fib(self, n: int) -> int:
        fibSeries = [-1] * (n+1)

        return self.fibHelper(n,fibSeries)

        

        
