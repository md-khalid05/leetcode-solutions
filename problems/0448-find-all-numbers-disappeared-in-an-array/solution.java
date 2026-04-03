class Solution {
    public List<Integer> findDisappearedNumbers(int[] arr) {
        List<Integer> list=new ArrayList<>();
        int i=0;
        int n=arr.length;
        while(i<n){
            int cIdx=arr[i]-1;
            if(arr[i]!=arr[cIdx]){
                int temp=arr[i];
                arr[i]=arr[cIdx];
                arr[cIdx]=temp;
            }
            else{
                i++;
            }
        }
        for(int j=0;j<n;j++){
            if(arr[j]!=(j+1)){
                list.add(j+1);
            }
        }
       return list;
    }
}
