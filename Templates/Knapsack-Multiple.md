# Multiple Knapsack

Each item can be taken at most `freq[i]` times. (0 based indexing of i)

Split freq into powers of 2 and the remainder, eg 13 -> 1,2,4,6. TC = O(W*(sum of log(freq)))

```cpp
vector<ll>dp(W+1,0);
for(ll i=0;i<n;i++){
    ll cnt=freq[i];
    for(ll b=1;cnt>0;b*=2){
        ll take=min(b,cnt);
        ll c=w[i]*take;
        ll val=v[i]*take;
        for(ll j=W;j>=c;j--){
            dp[j]=max(dp[j],dp[j-c]+val);
        }
        cnt-=take;
    }
}
```
