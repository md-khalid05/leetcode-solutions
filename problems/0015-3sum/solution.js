/**
 * @param {number[]} nums
 * @return {number[][]}
 */
var threeSum = function(nums) {
  const result=[];
     let n=nums.length;
     nums.sort((a,b)=>a-b);
     for(let i=0;i<n-2;i++){
        let j=i+1;
        let k=n-1;
        if(i!=0 && nums[i]==nums[i-1]){
                continue;
            }
        while(j<k){
         let sum=nums[i]+nums[j]+nums[k]; 
         if(sum==0){
            const temp=new Array(nums[i],nums[j],nums[k] );
           result.push([nums[i],nums[j],nums[k]])
            j++;
            k--;
            while(j<k && nums[j]==nums[j-1]){
                j++;
            }
            while(j<k && nums[k]==nums[k+1]){
                k--;
            }
         }
         else if(sum<0){
            j++;
         }  
         else{
            k--;
         }
     }  
    } 
    return result;  
};
