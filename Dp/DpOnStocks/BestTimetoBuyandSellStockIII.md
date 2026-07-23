# [Best Time to Buy and Sell Stock III](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/description/)  

>You are given an array prices where prices[i] is the price of a given stock on the ith day.  
Find the maximum profit you can achieve. You may complete at most two transactions.  
Note: You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).

![alt text](image-6.png)
```cpp  
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int pmin=INT_MAX,pmax=INT_MAX;
        vector<int>prev(prices.size(),0);
        for(int i=0;i<prices.size();i++){
            if(pmin>prices[i]){
                pmin=prices[i];
                pmax=prices[i];
            }
            if(pmax<prices[i]){
                pmax=prices[i];
            }
            if(i==0){
                prev[i]=pmax-pmin;
            }else{
                prev[i]=max(prev[i-1],pmax-pmin);
            }
        }
        int nmin=INT_MIN,nmax=INT_MIN;
        vector<int>next(prices.size(),0);
        for(int i=prices.size()-1;i>=0;i--){
            if(nmax<prices[i]){
                nmax=prices[i];
                nmin=prices[i];
            }
            if(nmin>prices[i]){
                nmin=prices[i];
            }
            if(i==prices.size()-1){
                next[i]=nmax-nmin;
            }else{
                next[i]=max(next[i+1],nmax-nmin);
            }
        }
        int ans=0;
        for(int i=0;i<prices.size();i++){
            ans=max(ans,prev[i]+next[i]);
        }
        return ans;
    }
};
```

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
![alt text](image-7.png) transactions
>we to reduce number of after selling because after selling a transaction is complete
```cpp  
class Solution {
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n=prices.size(),k=2;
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
        vector<vector<int>>dp(3,vector<int>(2,0));
        // 0->sell , 1->buy
        for(int i=prices.size()-1;i>=0;i--){
            vector<vector<int>>cur(3,vector<int>(2,0));
            for(int j=1;j<=2;j++){
                cur[j][1]=max(dp[j][1],-prices[i]+dp[j][0]);
                cur[j][0]=max(dp[j][0],+prices[i]+dp[j-1][1]);
            }
            dp=cur;
        }
        return dp[2][1];
    }
};
```
>NOTE WE CAN FURTHER OPTIMIZE BY CHAGNING THE LOOP AND DP AS DISCUSSED INT HE PREVIOUS PART