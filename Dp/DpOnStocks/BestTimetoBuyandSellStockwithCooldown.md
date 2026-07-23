# [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/description/)  

>You are given an array prices where prices[i] is the price of a given stock on the ith day.  
Find the maximum profit you can achieve. You may complete as many transactions as you like (i.e., buy one and sell one share of the stock multiple times) with the following restrictions:  
After you sell your stock, you cannot buy stock on the next day (i.e., cooldown one day).
Note: You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).

![alt text](image-10.png)

```cpp  
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n=prices.size(),cd=1;
        vector<vector<int>>dp(n+2,vector<int>(2,INT_MIN));
        // 0-> bought
        // 1->sold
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
>space optmized approach
```cpp  
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n=prices.size();
        vector<vector<int>>dp(2,vector<int>(2,0));
        // buy->0,sell=1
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