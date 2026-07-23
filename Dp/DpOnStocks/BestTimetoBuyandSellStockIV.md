# [Best Time to Buy and Sell Stock IV](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/description/)  

>You are given an integer array prices where prices[i] is the price of a given stock on the ith day, and an integer k.  
Find the maximum profit you can achieve. You may complete at most k transactions: i.e. you may buy at most k times and sell at most k times.  
Note: You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).

>EXACTLY SAME AS PREVIOUS QUESTION  
## DP SOLTUION
>3D DP

>in buy and sell stocks there are alot of ways u can do it =>hence we can try dp

>dp state=>indx,buy(0=can buy,1=cant buy),number of stocks sold  

>start from day 1 can buy =dp[0][1][2]=>hence this will be the answer

>dp[indx][1] => starting buying at indxth day , what is is maximum profit   
>dp[indx][0] => starting selling at indxth day , what is is maximum profit  

>possibilities==>buy max(--take -prices[indx]+dp[indx+1][0][k] ,--not take 0+dp[indx+1][1][k])
             ==>not buy max(--take +prices[indx]+dp[indx+1][1][k-1],--not take 0+dp[indx+1][0][k]) {in selling the stock we can now only buy and sell k-1 stocks after this}

>base case when end of array=> return 0 and the k==0 return 0
![alt text](image-7.png) 
>we to reduce number of after selling because after selling a transaction is complete
```cpp  
class Solution {
public:
    int maxProfit(int k, vector<int>& prices) {
        int n=prices.size();
        vector<vector<vector<int>>>dp(n+1,vector<vector<int>>(k+1,vector<int>(2,-1e9)));
        // dp[...][...][0]=bought a stock
        // dp[...][...][1]=sold a stock
        // i-> till what stock
        // j represent count of transactions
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
>space optimization
```cpp  
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        // dp
        vector<vector<vector<int>>>dp(prices.size()+1,vector<vector<int>>(k+1,vector<int>(2,0)));
        // 0->sell , 1->buy
        for(int i=prices.size()-1;i>=0;i--){
            for(int j=1;j<=k;j++){
                dp[i][j][1]=max(dp[i+1][j][1],-prices[i]+dp[i+1][j][0]);
                dp[i][j][0]=max(dp[i+1][j][0],+prices[i]+dp[i+1][j-1][1]);
            }
            // dp=cur;
        }
        return dp[0][k][1];
    }
};
```
>TRANSACTION_ID METHOD

>HERE WE COULD JUST COMBINE BUY/SELL AND CAP TO TRNASACTION ID AS TO COMPLETE A TRANSACTION WE NEED TO BUY AND SELL=>  
B  S  B  S  B  S ->ODD NUMBER SELL , EVEN NUMBER BUY 

![alt text](image-9.png)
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

>space optimized approach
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