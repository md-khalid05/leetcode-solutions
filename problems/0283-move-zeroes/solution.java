class Solution {
    public void moveZeroes(int[] nums) {
        
        int update=0;
       for(int i=0;i<nums.length;i++){
            if(nums[i]!=0){
            int temp=nums[update];
            nums[update]=nums[i];
            nums[i]=temp;
            update++;
        }
        // for(int x:nums){
        //     System.out.print(x+" ");
        // }
       } 
    }
}
