class Solution {
    public void duplicateZeros(int[] arr) {
      int n=arr.length;
       int count=0;
       for(int i=0;i<arr.length;i++){
            if(arr[i]==0){
                count++;
            }
       }
       int j=(n-1)+count;
       int i=n-1;

       while(i>=0){
       
        if(arr[i]==0){
            if(j<n){
                arr[j]=0;
                }
                j--;
                if(j<n){
                arr[j]=0; 
                }
                 j--;
                
            
        }
         else{
         if(j<n){
            arr[j]=arr[i];
          }
          j--;
         }
        i--;
       }
  
    }
}
