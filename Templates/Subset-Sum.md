# Subset Sum

Check if some items add up to C. Each item once. (1 based indexing of i)

```cpp
vector<bool>dp(C+1,false);
dp[0]=true;
for(int i=1;i<=n;i++){
    for(int j=C;j>=v[i];j--){
        if(dp[j-v[i]]){
            dp[j]=true;
        }
    }
}
```
