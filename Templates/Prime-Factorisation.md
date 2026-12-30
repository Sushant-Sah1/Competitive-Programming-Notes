# Prime Factorisation

- check prime factors only till sqrt(n)
- there can be at most 1 prime factor greater than sqrt(n), so if t!=1 at the end, t is that prime

Uses `primes` from [sieve](Sieve.md).

```cpp
map<ll,ll> factors(ll n,vector<ll>&primes){
    map<ll,ll>mp;
    ll t=n;
    for(auto i:primes){
        if(i*i<=t){
            while(t%i==0){
                mp[i]++;
                t=t/i;
            }
        }else{
            break;
        }
    }
    if(t!=1){
        mp[t]++;
    }
    return mp;
}
```
