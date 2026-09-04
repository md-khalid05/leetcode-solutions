class Solution {
    public int subarraySum(int[] nums, int k) {
        int n = nums.length;
        int count = 0;

        for (int left = 0; left < n; left ++){
            int windowSum = 0;

            for (int right = left; right < n; right ++){
                windowSum += nums[right];
                if (windowSum == k){
                    count += 1;
                }
            }
        }
        return count;

    }
}
