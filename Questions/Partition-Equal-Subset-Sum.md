# Partition Equal Subset Sum
[LeetCode 416](https://leetcode.com/problems/partition-equal-subset-sum/description/) | Rating: - | Status: from your DSA notes

> [!IMPORTANT]
> **Main object:** two parts with equal sum means one part has sum exactly total/2. The other part is then automatically total/2.

<!-- used:start -->
**Used in**
- [DP / Subset Sum](../Topics/DP/Subset-Sum/Questions.md#two-groups-means-only-one-group-has-to-be-made): Two groups means only one group has to be made
<!-- used:end -->

## Statement
Can the array be divided into two subsets with equal sum?

## Full logic
1. Let total = s. If s is odd it is not possible.
2. If one subset has sum s/2 then the rest also has s/2.
3. So it is just the subset sum problem with target s/2.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    bool canPartition(vector<int>& nums) {
        int sum=0;
        for(auto i:nums){
            sum+=i;
        }
        if(sum%2==1){
            return false;
        }
        int k=sum/2,n=nums.size();
        vector<vector<bool>>dp(k+1,vector<bool>(n+1,false));
        for(int i=0;i<=n;i++){
            dp[0][i]=true;
        }
        for(int i=1;i<=k;i++){
            for(int j=1;j<=n;j++){
                dp[i][j]=dp[i][j-1];
                if(i>=nums[j-1]){
                    dp[i][j]=dp[i][j]||dp[i-nums[j-1]][j-1];
                }
            }
        }
        return dp[k][n];
    }
};
```
</details>
