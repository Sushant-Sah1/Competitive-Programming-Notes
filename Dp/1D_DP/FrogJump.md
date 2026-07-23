[Frog Jump](https://www.naukri.com/code360/problems/frog-jump_3621012?leftPanelTabValue=SUBMISSION)

```cpp
#include <bits/stdc++.h> 
//RECURSION
int recur(vector<int>& heights,int n){
    if(n==0){
        return 0;
    }else if(n==1){
        return abs(heights[1] - heights[0]);
    }
    return min((abs(heights[n] - heights[n-1])+recur(heights,n-1)),(abs(heights[n] - heights[n-2])+recur(heights,n-2)));
    // }
}
//MEMO
int recur(vector<int>& heights,int n,vector<int>& dp){
    if(dp[n]!=-1){
        return dp[n];
    }
    if(n==0){
        return dp[n]=0;
    }else if(n==1){
        return dp[n]=abs(heights[1] - heights[0]);
    }
    return dp[n]=min((abs(heights[n] - heights[n-1])+recur(heights,n-1,dp)),(abs(heights[n] - heights[n-2])+recur(heights,n-2,dp)));
    // }
}
int frogJump(int n, vector<int> &heights)
{
    // RECURSIVE && RECUSIVE+MEMO
    // vector<int>dp(n,-1);
    // return recur(heights,n-1,dp);

    //DP APPROACH
    // vector<int>dp(n,-1);
    // dp[0]=0;
    // dp[1]=abs(heights[1] - heights[0]);
    // for(int i=2;i<n;i++){
    //     dp[i]=min((abs(heights[i] - heights[i-1])+dp[i-1]),(abs(heights[i] - heights[i-2])+dp[i-2]));
    // }
    // return dp[n-1];

    //SPACE OPTIMIZATION
    int prevprev=0;
    int prev=abs(heights[1] - heights[0]);
    int x;
    for(int i=2;i<n;i++){
        x=min((abs(heights[i] - heights[i-1])+prev),(abs(heights[i] - heights[i-2])+prevprev));
        prevprev=prev;
        prev=x;
    }
    return x;
}
```