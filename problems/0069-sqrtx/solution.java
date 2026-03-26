class Solution {
    public int mySqrt(int x) {
        // int i=0;
        // for(i=1;i*i<=x;i++){
        //     if(i*i==x){
        //         return i;
        //     }
        // }
        // return i-1;
        int start=1;
        int last=x;
        int result=0;
        while(start<=last){
            int mid=(start+last)/2;
            if(mid<=x/mid){
                result=mid;
                start=mid+1;
            }
            else{
                last=mid-1;
            }
        }
        return result;

    }
}
