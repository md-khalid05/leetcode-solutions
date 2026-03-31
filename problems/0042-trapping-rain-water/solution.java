class Solution {
    public int trap(int[] arr) {
    //   int[] left=new int[height.length];
    //   int[] right=new int[height.length];
    //   left[0]=height[0];
    //   right[height.length-1]=height[height.length-1];
    //   for(int i=1;i<height.length;i++){
        
    //     if(height[i]>left[i-1]){
    //         left[i]=height[i];
    //     }
    //     else{
    //         left[i]=left[i-1];
    //     }
    //   }
    //   for(int j=height.length-2;j>=0;j--){
    //       if(height[j]>right[j+1]){
    //         right[j]=height[j];
    //     }
    //     else{
    //         right[j]=right[j+1];
    //     }
    //   } 
    //   int result=0;
    //   for(int k=0;k<height.length;k++){
    //     result += Math.min(left[k],right[k])-height[k];
    //   }
    //   return result;

    int n=arr.length;
    int i=0;
    int j=n-1;
    int leftMax=0;
    int rightMax=0;
    int total=0;
    while(i<=j){
        leftMax=Math.max(leftMax,arr[i]);
        rightMax=Math.max(rightMax,arr[j]);

        if(leftMax<rightMax){
            total+=leftMax-arr[i];
            i++;
        }
        else{
            total+=rightMax-arr[j];
            j--;
        }
    }
    return total;
    }
}
