class Solution {
    public static int sumOdd(int n){
        int sum = 0;
        for(int i = 0; i < n; i++){
          sum += (2 * i + 1);
        }
        return sum;
    }
    public static int sumEven(int n){
        int sum = 0;
        for(int i = 0; i < n; i++){
            sum += (2 * i + 2);
        }
        return sum;
    }   
    public static int GCD(int num1, int num2){
        while (num2 != 0){
            int temp = num2;
            num2 = num1 % num2;
            num1 = temp; 
        }
        return  num1;
    } 
    public int gcdOfOddEvenSums(int n) {
        int Odd = sumOdd(n);
        int Even = sumEven(n);
        return GCD(Odd,Even);
        
    }
}
