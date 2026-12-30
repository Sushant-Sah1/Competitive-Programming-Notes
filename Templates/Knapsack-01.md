# 0/1 Knapsack

Each item can be taken only once. TC = O(n*W). (1 based indexing of i)

```cpp
for(int i=1;i<=n;i++){
    for(int j=W;j>=w[i];j--){
        dp[j]=max(dp[j],dp[j-w[i]]+v[i]);
    }
}
```
