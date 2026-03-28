class Solution {
    public int majorityElement(int[] nums) {
        Arrays.sort(nums);
        int n=nums.length;
        int count=1;
        int mid=n/2;
        int i=0;

        if (n == 1) return nums[0];

        for(i=0;i<n-1;i++){
            if(nums[i]==nums[i+1]){
                count++;
                if(count>mid){
                    return nums[i];
                }
            }
            else{
                    count=1;
                
            }
        }
        return nums[0];
    }
}
