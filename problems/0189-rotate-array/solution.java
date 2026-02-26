class Solution {

public static  void rotateArray(int[] nums,int start,int end){
    while(start<end){
        int a=nums[start];
        int b=nums[end];
        nums[start]=b;
        nums[end]=a;
        start++;
        end--;



    }
}

    public void rotate(int[] nums, int k) {
       int n=nums.length;
       k=k%n;
       rotateArray(nums,0,n-1);
       rotateArray(nums,0,k-1);
       rotateArray(nums,k,n-1);


    }
}
