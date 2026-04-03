class Solution {

    public int solve(int[] nums,int target, boolean isStarting){
            int start=0;
            int end=nums.length-1;
            int ans=-1;
            while(start<=end){
            int mid=(start+end)/2;
            if(nums[mid]==target){
                ans=mid;
                if(isStarting){
                    end=mid-1;
                }else{
                    start=mid+1;
                }
            }
            else if(nums[mid]<target){
                start=mid+1;
            }
            else{
                end=mid-1;
            }
        }
        return ans; 
    }
    public int[] searchRange(int[] nums, int target) {
        int[] result=new int[2];
        result[0]= solve(nums,target,true);
        result[1]=solve(nums,target,false);

        return result;
    }
}
