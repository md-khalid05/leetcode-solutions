class Solution {
    public int removeDuplicates(int[] nums) {
        int j=1;
        int n=nums.length;
        for(int i=0;i<n-1;i++){
            if(nums[i]==nums[i+1]){
                continue;
            }
            else{
                nums[j]=nums[i+1];
                j++;
            }
        }
        return j;
    }
}
