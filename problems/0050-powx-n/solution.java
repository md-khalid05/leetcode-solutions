class Solution {

    public static double solve(double x,int n){
        if(n==0){
            return 1.0;
        }
        double result=solve(x,n/2);
        double finalResult=(n%2==0)?result*result:result*result*x;

        return finalResult;
    }

    public double myPow(double x, int n) {
      if(n==0){
        return 1.0;
      }
      if(n<0){
        x=1/x;
        n=-n;
      }
      double finalResult=solve(x,n);
      return finalResult;
    }
}
