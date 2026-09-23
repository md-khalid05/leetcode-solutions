class Solution {
    public int[] shuffle(int[] nums, int n) {
        int[] arr = new int[2 * n];
        int m = nums.length + 1;
        int mid = m/2;
        int j = 0;
        int k = 1;
        for (int i = 0; i < n; i ++){
            arr[j] = nums[i];
            arr[k] = nums[mid + i];
            j += 2;
            k += 2;
        }
        return arr;
        
    }
}
