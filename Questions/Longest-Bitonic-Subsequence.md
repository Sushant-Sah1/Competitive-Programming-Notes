# Longest Bitonic Subsequence
[GeeksForGeeks](https://www.geeksforgeeks.org/problems/longest-bitonic-subsequence0824/1) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** fix the peak. Longest increasing from the left + longest increasing from the right - 1.

<!-- used:start -->
**Used in**
- [DP / Longest Increasing Subsequence](../Topics/DP/LIS/Questions.md#from-both-sides): From both sides
<!-- used:end -->

## Statement
Bitonic = first strictly increasing, then strictly decreasing. Find the longest such subsequence. Only increasing or only decreasing doesn't count.

## Full logic
1. Every bitonic subsequence has one peak. Fix the peak at i.
2. The left part is the LIS ending at i. The right part is the LIS ending at i when we come from the back.
3. The peak is counted in both, so length = front[i]+back[i]-1.
4. Both sides must have at least one more element, so use i only if front[i]>1 and back[i]>1.

**Example:** 1 2 5 3 2. For the peak 5: front = 3 (1 2 5), back = 3 (5 3 2). 3+3-1 = 5.

**Another way:** one pass with 2 states, dp[i][0] = increasing and dp[i][1] = already decreasing. The decreasing state can start only from an increasing one of length more than 1. The peak way is easier to think.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
  public:
    int longestBitonicSequence(int n, vector<int> &nums) {
        vector<vector<int>>dp(n);
        int ans=0;
        for(int i=0;i<n;i++){
            int inc=0;
            for(int j=0;j<i;j++){
                if(nums[i]>nums[j]){
                    inc=max(inc,dp[j][0]);
                }
            }
            dp[i].push_back(inc+1);
        }
        for(int i=n-1;i>=0;i--){
            int inc=0;
            for(int j=n-1;j>i;j--){
                if(nums[i]>nums[j]){
                    inc=max(inc,dp[j][1]);
                }
            }
            dp[i].push_back(inc+1);
        }
        for(int i=0;i<n;i++){
            if(dp[i][0]>1 && dp[i][1]>1){
                ans=max(ans,dp[i][0]+dp[i][1]-1);
            }
        }
        return ans;
    }
};
```
</details>

<details><summary><b>Code</b> (one pass with 2 states)</summary>

```cpp
class Solution {
  public:
    int longestBitonicSequence(int n, vector<int> &nums) {
        vector<vector<int>>dp(n,vector<int>(2,1));   // 0 = increasing, 1 = decreasing
        int ans=0;
        for(int i=1;i<n;i++){
            int dec=0,inc=0;
            for(int j=0;j<i;j++){
                if(nums[i]>nums[j]){
                    inc=max(inc,dp[j][0]);
                }else if(nums[i]<nums[j]){
                    if(dp[j][0]>1){
                        dec=max(dec,dp[j][0]);
                    }
                    if(dp[j][1]>2){
                        dec=max(dec,dp[j][1]);
                    }
                }
            }
            dp[i]={inc+1,dec+1};
            if(dec>0){
               ans=max(ans,dec+1);
            }
        }
        return ans;
    }
};
```
</details>
