# Best Time to Buy and Sell Stock III
[LeetCode 123](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** at most 2 transactions, so add "how many are used" to the state. Or cut the array in 2 parts with one transaction in each.

<!-- used:start -->
**Used in**
- [DP / DP on Stocks](../Topics/DP/Stocks/Questions.md#best-buying-day-before-this-one): Best buying day before this one
- [DP / DP on Stocks](../Topics/DP/Stocks/Questions.md#limited-number-of-times): Limited number of times
<!-- used:end -->

## Statement
Same as before, but at most 2 transactions. Find the max profit.

## Full logic
**With dp**
1. dp[i][j][0] = max money after day i, **holding**, in the j-th transaction.
2. dp[i][j][1] = max money after day i, **not holding**, j transactions used.
3. Buying starts a new transaction: `dp[i][j][0]=max(dp[i-1][j][0],dp[i-1][j-1][1]-price)`.
4. Selling finishes the same one: `dp[i][j][1]=max(dp[i-1][j][1],dp[i-1][j][0]+price)`.
5. dp[0][0][1]=0 and all the others start from a very small number. Answer = max of dp[n][j][1] over j.

**Without dp:** cut at index i. The first transaction ends till i, the second starts from i.

![working](../images/stock-3a.jpg)

- prev[i] = best single transaction in 0..i (least price from the left)
- next[i] = best single transaction in i..n-1 (max price from the right)
- answer = max of prev[i]+next[i]

Taking the two biggest increasing parts is wrong, because joining them can be better.

**Recursion which was written first**, cap = transactions left:

![recursion](../images/stock-3b.jpg)

**Example:** 3 3 5 0 0 3 1 4. (3-0)+(4-1) = 6.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n=prices.size(),k=2;
        vector<vector<vector<int>>>dp(n+1,vector<vector<int>>(k+1,vector<int>(2,-1e9)));
        dp[0][0][1]=0;
        for(int i=1;i<=n;i++){
            for(int j=0;j<=k;j++){
                if(j>=1){
                    dp[i][j][0]=max(dp[i-1][j][0],-prices[i-1]+dp[i-1][j-1][1]);
                    dp[i][j][1]=max(dp[i-1][j][1],+prices[i-1]+dp[i-1][j][0]);
                }else{
                    dp[i][j][0]=dp[i-1][j][0];
                    dp[i][j][1]=dp[i-1][j][1];
                }
            }
        }
        int ans=0;
        for(int i=0;i<=k;i++){
            ans=max(ans,dp[n][i][1]);
        }
        return ans;
    }
};
```
</details>
