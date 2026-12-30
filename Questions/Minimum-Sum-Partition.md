# Partition Into Two Subsets With Minimum Difference
[GeeksforGeeks](https://www.geeksforgeeks.org/problems/minimum-sum-partition3317/1) | Rating: - | Status: from your DSA notes

> [!IMPORTANT]
> **Main object:** if one part has sum s then the other has t-s. Difference is t-2*s, so make s as close to half of t as possible.

<!-- used:start -->
**Used in**
- [DP / Subset Sum](../Topics/DP/Subset-Sum/Questions.md#two-groups-means-only-one-group-has-to-be-made): Two groups means only one group has to be made
<!-- used:end -->

## Statement
Divide the array (non negative numbers) into two sets such that the difference of their sums is minimum. Find that difference.

## Full logic
1. Let total = t and let the smaller part have sum s. The other part has t-s.
2. Difference = (t-s)-s = t-2*s. So we want the biggest s which is <=t/2.
3. Do subset sum till t/2. One run tells us about every s, not only one target.
4. Go over all the possible s and take the minimum of t-2*s.

**Example:** 1 6 11 5. t=23, and we can make 11 (or 6+5). Difference = 23-22 = 1.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
  public:
    int minDifference(vector<int>& arr) {
        int t=0;
        for(auto i:arr){
            t+=i;
        }
        int n=arr.size();
        int sum=t/2;
        sum++;
        vector<vector<bool>>dp(sum+1,vector<bool>(n+1,false));
        for(int i=0;i<=n;i++){
            dp[0][i]=true;
        }
        for(int i=1;i<=sum;i++){
            for(int j=1;j<=n;j++){
                dp[i][j]=dp[i][j-1];
                if(arr[j-1]<=i){
                    dp[i][j]=dp[i][j]||dp[i-arr[j-1]][j-1];
                }
            }
        }
        int ans=INT_MAX;
        for(int i=0;i<=sum;i++){
            if(dp[i][n]){
                ans=min(ans,abs(2*i-t));
            }
        }
        return ans;
    }
};
```
</details>
