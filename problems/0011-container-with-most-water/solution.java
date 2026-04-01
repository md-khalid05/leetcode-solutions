class Solution {
    public int maxArea(int[] arr) {
       int n=arr.length;
        int left=0;
        int right=n-1;
        
        int waterCapacity=0;
        
        while(left<=right){
            int currentCapacity=0;
           if(arr[left]<arr[right]){
            currentCapacity=(right-left)*Math.min(arr[left],arr[right]);
            if(currentCapacity>waterCapacity){
                waterCapacity=currentCapacity;
            }
            left++;
           }
           else{
            currentCapacity=(right-left)*Math.min(arr[left],arr[right]);
            if(currentCapacity>waterCapacity){
                waterCapacity=currentCapacity;
            }
            right--;  
           }
        }
        return waterCapacity; 
    }
}
