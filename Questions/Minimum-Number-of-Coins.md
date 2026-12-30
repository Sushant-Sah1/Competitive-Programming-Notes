# Minimum Number of Coins
[GeeksforGeeks](https://www.geeksforgeeks.org/problems/-minimum-number-of-coins4426/1) | Rating: - | Status: from your DSA notes

> [!IMPORTANT]
> **Main object:** infinite supply, so after taking a coin you stay on the same coin: `dp[i][j-coin]` and not `dp[i-1][j-coin]`.

<!-- used:start -->
**Used in**
- [DP / Knapsack](../Topics/DP/Knapsack/Questions.md#infinite-supply-stay-on-the-same-item): Infinite supply, stay on the same item
<!-- used:end -->

## Statement
Notes of 1, 2, 5, 10 with infinite supply. Find the minimum number of them to make n.

## Full logic
1. dp[i][j] = minimum coins to make j using the first i types.
2. Making 0 needs 0 coins. Everything else starts as 1e9 (not possible yet).
3. For coin type i:
    - don't use it: dp[i-1][j]
    - use one: 1+dp[i][j-coin]. We stay on i, so it can be used again.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
  public:
    int findMin(int n) {
        vector<int>deno={1,2,5,10};
        vector<vector<int>>dp(deno.size()+1,vector<int>(n+1,1e9));
        for(int i=1;i<=deno.size();i++){
            dp[i][0]=0;
        }
        for(int i=1;i<=deno.size();i++){
            for(int j=1;j<=n;j++){
                dp[i][j]=dp[i-1][j];
                if(deno[i-1]<=j){
                    dp[i][j]=min(dp[i][j],1+dp[i][j-deno[i-1]]);
                }
            }
        }
        return dp[deno.size()][n];
    }
};
```
</details>
