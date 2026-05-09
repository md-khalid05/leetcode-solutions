class Solution {
    public int longestConsecutive(int[] nums) {
        Arrays.sort(nums);
        int n=nums.length;
        int count=1;
        int maxCount=1;
        if(n == 0){
            return 0;
        }

        for (int i=0;i<n-1;i++){
            if(nums[i]==nums[i+1]){
                
                continue;
            }
            else if((nums[i]+1) == (nums[i+1])){
                count++;
            }
            else{
               maxCount=Math.max(count,maxCount);
               count=1;
            }
        }

        return Math.max(count,maxCount);

        
    }
}
