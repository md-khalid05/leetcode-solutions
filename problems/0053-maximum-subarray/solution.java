class Solution {
    public int maxSubArray(int[] nums) {
        int maxSum=nums[0];
        int currentSum=nums[0];
        for(int i=1;i<nums.length;i++){
            // int sum=0;
            //  for(int j=i;j<nums.length;j++){
            //     if(sum<0){
            //         sum=0;
            //         ans=ans+sum;
            //     }
            //     else{
            //         sum=sum+nums[j];
            //     }
                
            //     if(sum>ans){
            //         ans=sum;
            //     }
            currentSum=Math.max(nums[i],currentSum+nums[i]);
            maxSum=Math.max(currentSum,maxSum);


            }
            return maxSum;
        }
         
    }

