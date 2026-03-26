class Solution {
    public static int gcd(int a,int b){
            int result=0;
            if(b==0){
                return a;
            }
            else{
                result=gcd(b,a%b);
            }
            return result;
        }
    public int findGCD(int[] nums) {
        int n=nums.length;
        Arrays.sort(nums);
        int a=nums[0];
        int b=nums[n-1];
        int finalResult=gcd(a,b);
        return finalResult;
    }
}
