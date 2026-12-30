# Best Time to Buy and Sell Stock IV
[LeetCode 188](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/description/) | Rating: - | Status: from your notes

> [!IMPORTANT]
> **Main object:** the operations always go buy, sell, buy, sell... So one number (which operation is next) has both "holding or not" and "how many used".

<!-- used:start -->
**Used in**
- [DP / DP on Stocks](../Topics/DP/Stocks/Questions.md#limited-number-of-times): Limited number of times
<!-- used:end -->

## Statement
At most k transactions. Find the max profit.

## Full logic
1. The dp of [Stock III](Stock-III.md) works with k in place of 2.
2. **Shorter:** number the operations: 0 = first buy, 1 = first sell, 2 = second buy, 3 = second sell... till 2k-1.
    - even = the next one is a buy
    - odd = the next one is a sell

![working](../images/stock-4.jpg)

3. dp[i][t] = max money from day i to the end if the next operation is t.
    - t even: `max(-price+dp[i+1][t+1],dp[i+1][t])`
    - t odd: `max(price+dp[i+1][t+1],dp[i+1][t])`
4. dp[..][2k]=0, nothing left. At the end of the days it is 0. Answer dp[0][0].
5. Each row uses only the next row, so one array and a copy. TC = O(n*k).

**Example:** k=2, 3 2 6 5 0 3. (6-2)+(3-0) = 7.

<details><summary><b>Code</b></summary>

```cpp
class Solution {
public:
    int maxProfit(int k, vector<int>& prices) {
        int n=prices.size();
        vector<int>dp(2*k+1,0);
        for(int i=n-1;i>=0;i--){
            vector<int>cur(2*k+1,0);
            for(int j=2*k-1;j>=0;j--){
                if(j%2==0){
                    cur[j]=max(-prices[i]+dp[j+1],dp[j]);
                }else{
                    cur[j]=max(+prices[i]+dp[j+1],dp[j]);
                }
            }
            dp=cur;
        }
        return dp[0];
    }
};
```
</details>

<details><summary><b>Code</b> (full table for the numbered operations)</summary>

```cpp
class Solution {
public:
    int maxProfit(int k, vector<int>& prices) {
        int n=prices.size();
        vector<vector<int>>dp(n+1,vector<int>(2*k+1,0));
        for(int i=n-1;i>=0;i--){
            for(int j=2*k-1;j>=0;j--){
                if(j%2==0){
                    dp[i][j]=max(-prices[i]+dp[i+1][j+1],dp[i+1][j]);
                }else{
                    dp[i][j]=max(+prices[i]+dp[i+1][j+1],dp[i+1][j]);
                }
            }
        }
        return dp[0][0];
    }
};
```
</details>

<details><summary><b>Code</b> (dp of Stock III with k in place of 2)</summary>

```cpp
class Solution {
public:
    int maxProfit(int k, vector<int>& prices) {
        int n=prices.size();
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
