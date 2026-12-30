# Subset Sum Problem
[GeeksforGeeks](https://www.geeksforgeeks.org/problems/subset-sum-problem-1611555638/1) | Rating: - | Status: from your DSA notes

> [!IMPORTANT]
> **Main object:** a sum i can be made if it was already possible without this element, or if `i-arr[j]` was possible before it.

<!-- used:start -->
**Used in**
- [DP / Subset Sum](../Topics/DP/Subset-Sum/Questions.md#take-it-or-not-take-it): Take it or not take it
<!-- used:end -->

## Statement
Given positive numbers and a value sum. Is there a subset which adds up to sum?

## Full logic
1. dp[i][j] = can we make sum i using the first j elements.
2. Sum 0 is always possible (take nothing), so dp[0][j]=true.
3. For element j there are two choices:
    - not take: dp[i][j-1]
    - take: dp[i-arr[j-1]][j-1], only if arr[j-1]<=i
4. Answer is dp[sum][n].

## What went wrong
The old note had `dp[i-1][j]` for "not take". Here i is the sum, so it means "sum i-1 was possible", which is wrong. It starts from dp[0][j]=true and then makes everything true, so the answer is always yes. It has to be `dp[i][j-1]`, the same sum with one element less.

**Keep in mind:** always check which index is the sum and which one is the element.

<details><summary><b>Code</b> (fixed)</summary>

```cpp
class Solution {
  public:
    bool isSubsetSum(vector<int>& arr, int sum) {
        int n=arr.size();
        vector<vector<bool>>dp(sum+1,vector<bool>(n+1,false));
        for(int i=0;i<=n;i++){
            dp[0][i]=true;
        }
        for(int i=1;i<=sum;i++){
            for(int j=1;j<=n;j++){
                dp[i][j]=dp[i][j-1];
                if(i>=arr[j-1]){
                    dp[i][j]=dp[i][j] || dp[i-arr[j-1]][j-1];
                }
            }
        }
        return dp[sum][n];
    }
};
```
</details>
