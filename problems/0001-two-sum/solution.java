class Solution {
    public int[] twoSum(int[] nums, int target) {
        int n = nums.length;
        int [] arr = new int[2];
        int s = 0;
        while(s < n){
            int slow = nums[s];
            for(int i = s+1; i < n; i++){
                if(nums[i] + slow == target){
                    arr[0] = s;
                    arr[1] = i;
                    return arr;
                }
            }
            
            s++;
        }
        return arr;
    }
}
