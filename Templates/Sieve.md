# Sieve

```cpp
vector<bool>sieve(1e6+1,true);
vector<ll>primes;
sieve[0]=false;
sieve[1]=false;
for(ll i=2;i<=1e6;i++){
    if(sieve[i]){
        primes.push_back(i);
        for(ll j=2*i;j<=1e6;j+=i){
            sieve[j]=false;
        }
    }
}
```
