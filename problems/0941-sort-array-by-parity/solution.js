/**
 * @param {number[]} nums
 * @return {number[]}
 */
var sortArrayByParity = function(nums) {
     let n=nums.length;
        let j=0;
        for(let i=0;i<n;i++){
            if(nums[i]%2==0 ){
                let temp=nums[i];
                nums[i]=nums[j];
                nums[j]=temp;
                j++;
            }
       
        }
        return nums;
};
