class Solution {
    public void merge(int[] nums1, int m, int[] nums2, int n) {
    //  int i=0;
    //  int j=0;
    //  int l=m+n;
     
    //  while((i>=0 && i<(l)) &&(j>=0 && j<n)){
    //     if(nums1[i]>0 && nums1[i]<=nums2[j]){
    //         i++;
    //     }
    //     else{
    //         nums1[(l-1)-j]=nums2[j];
    //         j++;
    //     }
    //  }
    //  Arrays.sort(nums1);   

    int i=m-1;
     int j=n-1;
     int l=nums1.length;
     int k=l-1;
     while(j>=0 ){
        if(i>=0 && nums1[i]>nums2[j]){
          nums1[k] =nums1[i];
          i--;
           
        }
        else{
            nums1[k]=nums2[j];
            j--;
        
        }
        k--;
     }
    }
}
