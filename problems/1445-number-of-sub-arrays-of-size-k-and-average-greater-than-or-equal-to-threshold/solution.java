class Solution {
    public int numOfSubarrays(int[] arr, int k, int threshold) {
        int n = arr.length;
        int windowSum = 0;
        int count = 0;
        int left = 0;

        for (int right = 0; right < n; right ++){
            windowSum += arr[right];

            if (right - left + 1 == k){
                int avg = windowSum / k;
                
                if(avg >= threshold ){
                    count += 1;
                }
                windowSum -= arr[left];
                left += 1;
            }

        }

        return count;
    }
}
