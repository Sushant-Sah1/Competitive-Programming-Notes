# [Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/)  

>You are given an array prices where prices[i] is the price of a given stock on the ith day, and an integer fee representing a transaction fee.  
Find the maximum profit you can achieve. You may complete as many transactions as you like, but you need to pay the transaction fee for each transaction.  
Note:  
You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).
The transaction fee is only charged once for each stock purchase and sale.

>JUST AD TRANSACTION FEE AT SELL.
```cpp  
class Solution {
public:
    int maxProfit(vector<int>& prices, int fee) {
        int n=prices.size();
        vector<vector<int>>dp(n+1,vector<int>(2,INT_MIN));
        // 0->buy
        // 1->sell
        dp[0][1]=0;
        for(int i=1;i<=n;i++){
            dp[i][0]=max(dp[i-1][0],-prices[i-1]-fee+dp[i-1][1]);
            dp[i][1]=max(dp[i-1][1],+prices[i-1]+dp[i-1][0]);
        }
        return dp[n][1];
    }
};  
```
>space optmized approach
```cpp  
class Solution {
public:
    int maxProfit(vector<int>& prices, int fee) {
        int n=prices.size();
        vector<int>dp(2,0);
        // buy->0,sell->1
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