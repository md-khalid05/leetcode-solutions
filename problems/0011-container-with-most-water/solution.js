/**
 * @param {number[]} height
 * @return {number}
 */
var maxArea = function(arr) {
    let n=arr.length;
        let left=0;
        let right=n-1;
        
        let waterCapacity=0;
        
        while(left<=right){
            let currentCapacity=0;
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
};
