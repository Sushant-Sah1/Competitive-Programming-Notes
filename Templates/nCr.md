# nCr

Uses [binpow](BinPow.md). Make `fact` once in main and pass it to `f`.

```cpp
vector<ll>fact={1};
ll mod=998244353;
for(ll i=1;i<=2e5;i++){
    fact.push_back((fact.back()*i)%mod);
}
```

nCr (only when n>=r and r>=0):
```cpp
ll x=fact[n];
x=(x*binpow(fact[r],mod-2,mod))%mod;
x=(x*binpow(fact[n-r],mod-2,mod))%mod;
```
