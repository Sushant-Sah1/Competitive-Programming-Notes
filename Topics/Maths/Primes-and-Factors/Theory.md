# Primes and Factors

[Questions for this](Questions.md) | [Home](../../../README.md)

## Factors of a number
If i divides n, then n/i also divides n. One of them is always <=sqrt(n). So check only till sqrt(n), and the other one is found by dividing.
```cpp
vector<ll>d;
for(ll i=1;i*i<=x;i++){
    if(x%i==0){
        d.push_back(i);
        if(i!=x/i){
            d.push_back(x/i);
        }
    }
}
```
**Use case:** x=12. i=1 gives 1 and 12, i=2 gives 2 and 6, i=3 gives 3 and 4.

A number till 1e5 has at most 128 factors, so looping over the factors is cheap.

**Perfect square:** factors come in pairs (i and n/i), one before sqrt(n) and one after it. Only when m*m=n, m is paired with itself and adds just 1. So a number is a perfect square exactly when it has an **odd** number of factors. 16 has 1 2 4 8 16, that is 5.

## Sieve
Finds all the primes till N. Start with everything prime. For each prime, cross out all its multiples.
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
**Use case:** till 10. 2 removes 4 6 8 10, 3 removes 6 9. Left: 2 3 5 7.

![numbers left after 2 and 3](../../../images/sieve.png)

TC is about N log log N. Do it once in main and not in every test.

## Facts about primes
- all primes bigger than 3 are of the form 6k-1 or 6k+1. (6k, 6k+2, 6k+4 are even, and 6k+3 is divisible by 3)
- number of primes <=n is about n/ln(n)
- the k-th prime is about k*ln(k)

## Prime factorisation
- check the primes only till sqrt(n), and divide n by them while possible
- there can be **at most 1** prime factor greater than sqrt(n), as two of them would be more than n. So if t!=1 at the end, t is that prime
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
**Use case:** 84. By 2: 42, 21. By 3: 7. Then 5*5>7 so stop, 7 is left. {2:2, 3:1, 7:1}

primes till 1e6 are enough for n till 1e12.

**Only the biggest prime factor is asked:** same loop, just keep the max of the primes which divide, and compare it with t at the end if t!=1.

## Looping over multiples
For every x from 1 to N, going through all its multiples x, 2x, 3x... takes N/1+N/2+N/3+... which is about N log N in total. So it is fine for N=2e5.

## Ideas and their questions
<!-- ideas:start -->
- [Only the divisors matter](Questions.md#only-the-divisors-matter): Valuable Cards, Tree Colorings
<!-- ideas:end -->
