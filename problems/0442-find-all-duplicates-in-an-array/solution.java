class Solution {
    public List<Integer> findDuplicates(int[] nums) {
       List<Integer> list=new ArrayList<>();
       Arrays.sort(nums);
       int n=nums.length;
    //    int i=0;
       for(int i=0;i<n-1;i++){
        int j=i+1;
        if(nums[i]==nums[j]){
            list.add(nums[i]);    
        }
       }
       
       return list;
    }
}
