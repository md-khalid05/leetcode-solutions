class Solution {
    public boolean isMonotonic(int[] nums) {
        boolean flag1=true;
        for(int i=0;i<nums.length-1;i++){
            if(nums[i]<nums[i+1]){
                flag1=false;
                break;
            }
        }
        boolean flag2=true;
        for(int j=0;j<nums.length-1;j++){
            if(nums[j]>nums[j+1]){
                flag2=false;
                break;
            }
        }
        if(flag1!=true && flag2!=true){
            return false;
        } 
        return true;
    }
}
