class Solution {
    public int firstMissingPositive(int[] nums) {
        int i=0;
        int n=nums.length;
        while(i<n){
            int cIdx=nums[i]-1; 
            if(nums[i]>0 && nums[i]<n && nums[i]!=nums[cIdx]){
                int temp=nums[i];
                nums[i]=nums[cIdx];
                nums[cIdx]=temp;
            }else{
                i++;
            }
        }
        for(int j=0;j<n;j++){
            if(nums[j]!=(j+1)){
               return j+1;
            }
        }
      return n+1;
    }
}
