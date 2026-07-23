# [Rod Cutting](https://www.geeksforgeeks.org/problems/rod-cutting0840/1)  

>Given a rod of length n inches and an array price[], where price[i] denotes the value of a piece of length i. Your task is to determine the maximum value obtainable by cutting up the rod and selling the pieces.
Note: n = size of price, and price[] is 1-indexed array.

```cpp  
// User function Template for C++

class Solution {
  public:
    int cutRod(vector<int> &price) {
        // code here
        // same as unbound knapsack problem, wieghts =lenght of each sticks and capcaity =total sticklenght
        vector<vector<int>>dp(price.size()+1,vector<int>(price.size()+1,0));
        for(int i=1;i<=price.size();i++){
            for(int j=1;j<=price.size();j++){
                dp[i][j]=dp[i-1][j];
                if(j>=i){
                    dp[i][j]=max(dp[i][j],price[i-1]+dp[i][j-i]);
                }
            }
        }
        return dp[price.size()][price.size()];
    }
};
```
