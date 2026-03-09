class Solution {
    public int singleNumber(int[] nums) {
       boolean signal=false;
        int n=nums.length;
        int j=0;
    //   for( int i=0;i<n-2;i++){
        Arrays.sort(nums);
    //   } 
      for( j=0;j<n-2;j=j+3){
        if((nums[j]^nums[j+1])!=0){
            return nums[j];
        }
      }
       
     return nums[j]; 
    }
}
