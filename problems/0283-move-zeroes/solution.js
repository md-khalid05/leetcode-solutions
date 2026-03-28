/**
 * @param {number[]} nums
 * @return {void} Do not return anything, modify nums in-place instead.
 */
var moveZeroes = function(nums) {
    let change=0;
    let n=nums.length;
    for(let i=0;i<n;i++){
        if(nums[i]!=0){
            let temp=nums[change];
            nums[change]=nums[i];
            nums[i]=temp;
            change++;
        }
    }
};
