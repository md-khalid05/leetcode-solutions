/**
 * @param {number[]} height
 * @return {number}
 */
var trap = function(height) {
    let n=height.length;
    let i=0;
    let j=n-1;
    let leftMax=0;
    let rightMax=0;
    let total=0;
    while(i<=j){
        leftMax=Math.max(leftMax,height[i]);
        rightMax=Math.max(rightMax,height[j]);

        if(leftMax<rightMax){
            total+=leftMax-height[i];
            i++;
        }
        else{
            total+=rightMax-height[j];
            j--;
        }
    }
    return total;
};
