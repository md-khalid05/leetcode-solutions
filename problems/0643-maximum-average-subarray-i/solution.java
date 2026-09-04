class Solution {
    public double findMaxAverage(int[] nums, int k) {
        int n = nums.length;
        int maxSum = Integer.MIN_VALUE;
        int windowSum = 0;
        int left = 0 ;

        for (int right = 0; right < n; right++){
            windowSum += nums[right];

            if (right - left + 1 == k){
                maxSum = Integer.max(maxSum, windowSum);
                windowSum -= nums[left];
                left ++;
            }
        }
        return (double) maxSum/k;
    }
}
