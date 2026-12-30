# Best Time to Buy and Sell Stock with Cooldown
[LeetCode 309](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** buying today uses the "not holding" value from 2 days before, not from yesterday.

<!-- used:start -->
**Used in**
- [DP / DP on Stocks](../Topics/DP/Stocks/Questions.md#holding-or-not-holding): Holding or not holding
<!-- used:end -->

## Statement
As many transactions as you want, but after selling you can't buy on the next day. Find the max profit.

## Full logic
1. Same two states as [Stock II](Stock-II.md).
2. Only the buy changes. If we buy on day i, the last sell was on day i-2 or before: `dp[i][0]=max(dp[i-1][0],dp[i-2][1]-price)`.
3. Selling is the same as before.
4. We go back by 2, so the dp is shifted by one more place, to never go outside the array. dp[0][1] and dp[1][1] are both 0.

![recursion](../images/cooldown-1.jpg)

**Example:** 1 2 3 0 2. Buy 1, sell 2, cooldown, buy 0, sell 2. Answer 3.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n=prices.size(),cd=1;
        vector<vector<int>>dp(n+2,vector<int>(2,INT_MIN));
        dp[1][1]=0;
        dp[0][1]=0;
        for(int i=2;i<=n+1;i++){
            dp[i][0]=max(dp[i-1][0],-prices[i-2]+dp[i-1-cd][1]);
            dp[i][1]=max(dp[i-1][1],+prices[i-2]+dp[i-1][0]);
        }
        return dp[n+1][1];
    }
};
```
</details>

<details><summary><b>Code</b> (less space, from the last day)</summary>

```cpp
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n=prices.size();
        vector<vector<int>>dp(2,vector<int>(2,0));
        for(int i=n-1;i>=0;i--){
            vector<int>cur(2,0);
            cur[0]=max(-prices[i]+dp[0][1],dp[0][0]);
            cur[1]=max(prices[i]+dp[1][0],dp[0][1]);
            dp[1]=dp[0];
            dp[0]=cur;
        }
        return dp[0][0];
    }
};
```
</details>
