class Solution {
    public int[] replaceElements(int[] nums) {
       int n=nums.length;
       for(int i=0;i<n;i++){
        int max=0;
        for(int j=i+1;j<n;j++){
                if(nums[j]>max){
                    max=nums[j];
                }
            
        }
        if(i==n-1){
            max=-1;
        }
        nums[i]=max;
       }
       return nums; 
    }
}
