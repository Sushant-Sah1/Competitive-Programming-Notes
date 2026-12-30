# Subset Sum With Bitset

Only for checking if a sum can be made or not. TC = O(n*C/64)

- taking v[i] is the same as shifting dp by v[i]
- `bitset<N>` needs N fixed at compile time, so use the maximum constraint

```cpp
bitset<200001>dp;
dp[0]=1;
for(int i=0;i<n;i++){
    dp=(dp|(dp<<v[i]));
}
```
