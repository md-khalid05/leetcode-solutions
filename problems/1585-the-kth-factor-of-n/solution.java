class Solution {
    public int kthFactor(int n, int k) {
       
        int p=k-1;
        ArrayList<Integer> list = new ArrayList<>();
        for(int i=1;i<=n;i++){
            if(n%i==0){
                list.add(i);
            }
        }
        for(int i=0;i<list.size();i++){
            
            if(i==p){
                return list.get(i);
            }
        }
        return -1;
    }
}
