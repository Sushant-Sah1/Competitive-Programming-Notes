# Number of Longest Increasing Subsequence
[LeetCode 673](https://leetcode.com/problems/number-of-longest-increasing-subsequence/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** keep the count of ways next to the best length. When the length gets better the count starts again, when it is equal the counts are added.

<!-- used:start -->
**Used in**
- [DP / Longest Increasing Subsequence](../Topics/DP/LIS/Questions.md#best-one-ending-at-i): Best one ending at i
<!-- used:end -->

## Statement
Return how many longest strictly increasing subsequences the array has.

## Full logic
1. dp[i] = best length ending at i. dpc[i] = in how many ways we get this length.
2. For every j<i with nums[j]<nums[i], compare dp[j] with the best till now (t):
    - dp[j]>t: a better length, so t=dp[j] and the count becomes dpc[j]
    - dp[j]==t: same length from another place, so add dpc[j]
3. Nothing smaller on the left: length 1 and count 1.
4. Answer = sum of dpc[i] for all i where dp[i] is the maximum. It can end at many places.

**Example:** 1 3 5 4 7. dp = 1 2 3 3 4, dpc = 1 1 1 1 2. For the 7, both 5 and 4 give length 3, so 1+1=2. Answer 2.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int findNumberOfLIS(vector<int>& nums) {
        int n=nums.size();
        vector<int>dp(n,-1),dpc(n,0);
        int maxi=0;
        for(int i=0;i<n;i++){
            int t=0,tc=1;
            for(int j=0;j<i;j++){
                if(nums[j]<nums[i]){
                    if(dp[j]==t){
                        tc+=dpc[j];
                    }else if(dp[j]>t){
                        t=dp[j];
                        tc=dpc[j];
                    }
                }
            }
            dp[i]=1+t;
            dpc[i]=tc;
            maxi=max(maxi,dp[i]);
        }
        int ans=0;
        for(int i=0;i<n;i++){
            if(dp[i]==maxi){
                ans+=dpc[i];
            }
        }
        return ans;
    }
};
```
</details>
