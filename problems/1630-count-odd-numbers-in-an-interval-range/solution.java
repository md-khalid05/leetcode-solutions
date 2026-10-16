class Solution {
    public int countOdds(int low, int high) {

        if (low % 2 == 0 && high % 2 == 0){
            int temp = high - low;
            return temp / 2;
            }
        else{
            int temp = high - low + 1;
            if (temp % 2 == 0){
                return temp / 2;
                }
            else
            {
                return (temp - 1) / 2 + 1;
            }
        }     
        
    }
}
