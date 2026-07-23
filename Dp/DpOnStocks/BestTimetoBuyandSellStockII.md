# [Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/description/)  

>You are given an integer array prices where prices[i] is the price of a given stock on the ith day.   
On each day, you may decide to buy and/or sell the stock. You can only hold at most one share of the stock at any time. However, you can sell and buy the stock multiple times on the same day, ensuring you never hold more than one share of the stock.   
Find and return the maximum profit you can achieve.

![alt text](image-4.png)
```cpp  
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        // greedy
        int ans=0,b=prices[0],prev=prices[0];
        for(int i=1;i<prices.size();i++){
            if(prices[i]>=prev){
                prev=prices[i];
            }else{
                ans+=prev-b;
                b=prices[i];
                prev=prices[i];
            }
        }
        ans+=prev-b;
        return ans;
    }
};
```

## DP SOLTUION

>in buy and sell stocks there are alot of ways u can do it =>hence we can trry dp

>dp state=>indx,buy(0=can buy,1=cant buy)  

>start from day 1 can buy =dp[0][1]=>hence this will be the answer

>dp[indx][1] => maximum revenue u have given u have bought a stock till i-1th index , what is is maximum profit   
>dp[indx][0] => maximum revenue u have given u have sold a stock till i-1th index , what is is maximum profit  

>possibilities==>buy max(--take -prices[indx]+dp[indx+1][0] ,--not take dp[indx+1][1])
             ==>not buy max(--take +prices[indx]+dp[indx+1][1],--not take dp[indx+1][0]) 


```cpp  
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n=prices.size();
        vector<int>cs(n+1,-1e9),cb(n+1,-1e9);
        cs[0]=0;
        for(int i=1;i<=n;i++){
            cb[i]=max(cb[i-1],-prices[i-1]+cs[i-1]);
            cs[i]=max(cs[i-1],prices[i-1]+cb[i-1]);
        }
        return cs[n];
    }
};
```