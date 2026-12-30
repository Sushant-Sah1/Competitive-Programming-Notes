# Complete Knapsack

Each item can be taken as many times as you want. TC = O(n*W). (1 based indexing of i)

```cpp
for(int i=1;i<=n;i++){
    for(int j=w[i];j<=W;j++){
        dp[j]=max(dp[j],dp[j-w[i]]+v[i]);
    }
}
```
