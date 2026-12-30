# Best Time to Buy and Sell Stock with Transaction Fee
[LeetCode 714](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** same as Stock II, only subtract the fee once per transaction.

<!-- used:start -->
**Used in**
- [DP / DP on Stocks](../Topics/DP/Stocks/Questions.md#holding-or-not-holding): Holding or not holding
<!-- used:end -->

## Statement
As many transactions as you want, each one costs a fee. Find the max profit.

## Full logic
1. Same two states as [Stock II](Stock-II.md).
2. One transaction = one buy and one sell, so subtract the fee in only one of them. In the code it is at the buy.
    - `dp[i][0]=max(dp[i-1][0],dp[i-1][1]-price-fee)`
    - `dp[i][1]=max(dp[i-1][1],dp[i-1][0]+price)`

**Example:** 1 3 2 8 4 9, fee 2. (8-1-2)+(9-4-2) = 8.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int maxProfit(vector<int>& prices, int fee) {
        int n=prices.size();
        vector<vector<int>>dp(n+1,vector<int>(2,INT_MIN));
        dp[0][1]=0;
        for(int i=1;i<=n;i++){
            dp[i][0]=max(dp[i-1][0],-prices[i-1]-fee+dp[i-1][1]);
            dp[i][1]=max(dp[i-1][1],+prices[i-1]+dp[i-1][0]);
        }
        return dp[n][1];
    }
};
```
</details>

<details><summary><b>Code</b> (less space, from the last day)</summary>

```cpp
class Solution {
public:
    int maxProfit(vector<int>& prices, int fee) {
        int n=prices.size();
        vector<int>dp(2,0);
        for(int i=n-1;i>=0;i--){
            vector<int>cur(2,0);
            cur[0]=max(-prices[i]+dp[1],dp[0]);
            cur[1]=max(prices[i]-fee+dp[0],dp[1]);
            dp=cur;
        }
        return dp[0];
    }
};
```
</details>
