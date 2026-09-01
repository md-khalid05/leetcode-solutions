class Solution {
    public boolean isPowerOfTwo(int n) {
        if (n < 0){
            return false;
            }
        int count = 0;
        while (n != 0){
        int lastDigit = n & 1;
        if (lastDigit == 1){
            count += 1;
        }
        n = n >> 1;
        }
        if (count == 1){
            return true;
        }
        else{
            return false;
       }

       
        
    }
}
