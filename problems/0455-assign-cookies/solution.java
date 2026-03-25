class Solution {
    public int findContentChildren(int[] g, int[] s) {
        Arrays.sort(s);
        Arrays.sort(g);
        int gl=g.length;
        int sl=s.length;
        // int size=(gl>sl)?sl:gl;
        int j=0;
        int i=0;
        int count=0;
        while(i<gl && j<sl){
            if(g[i]<=s[j]){
                count++;
                i++;
                j++;
            }
            else if(g[i]>s[i]){
                j++;
            }
        }
        return count;
    }
}
