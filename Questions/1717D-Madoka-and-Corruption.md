# Madoka and The Corruption Scheme
[1717D](https://codeforces.com/problemset/problem/1717/D) | Rating: 1900 | Status: solved

> [!IMPORTANT]
> **Main object:** every participant is a path of n matches, and it needs some of them flipped. So count the people by the number of flips they need: C(n,i).

<!-- used:start -->
**Used in**
- [Maths / Combinatorics](../Topics/Maths/Combinatorics/Questions.md#choose-the-places-then-multiply): Choose the places, then multiply
<!-- used:end -->

## Statement
A knockout tournament with 2^n players. Madoka sets the places and who wins each match. The sponsors can flip at most k results. She wants the winner to have the lowest number possible. Which number can she guarantee?

n<=1e5, k<=1e9

## Full logic
1. A player wins if the results on their path (n matches, one per round) are all in their favour.
2. On this path, some of the matches are already won and some are lost. The sponsors have to flip only the lost ones.
3. Who needs exactly i flips? In each round, the match is either won or lost, so a player is a choice of which i rounds are lost. That is **C(n,i)** players.

    ![flips needed by each player, n=2](../images/1717D-1.png)

4. The sponsors can make anyone win who needs <=k flips. That is C(n,0)+C(n,1)+...+C(n,k) players.
5. Madoka puts the smallest numbers on these places. So the worst winner is exactly this count.
6. If k>=n everyone can win: 2^n.
7. fact and binpow for nCr. TC = O(min(n,k) log mod).

**Example:** n=2, k=1. C(2,0)+C(2,1) = 1+2 = 3.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/106553): same.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

long long binpow(long long a, long long b, long long m) {
    a %= m;
    long long res = 1;
    while (b > 0) {
        if (b & 1)
            res = res * a % m;
        a = a * a % m;
        b >>= 1;
    }
    return res;
}

void f(){
    long long n;cin>>n;
    ll k;cin>>k;
    ll mod=1e9+7;
    if(k>=n){
        ll ans=binpow(2,n,mod);
        cout<<ans<<endl;
        return;
    }
    vector<ll>fact={1};
    for(ll i=1;i<=n;i++){
        fact.push_back((fact.back()*i)%mod);
    }
    ll ans=0;
    for(ll i=0;i<=k;i++){
        ll ncr=(binpow(fact[i],mod-2,mod)*binpow(fact[n-i],mod-2,mod))%mod;
        ncr=(fact[n]*ncr)%mod;
        ans=(ans+ncr)%mod;
    }
    cout<<ans<<endl;
}

int main(){ 
   #ifndef ONLINE_JUDGE
       freopen("C:/dev/cp/input.txt", "r", stdin);
       freopen("C:/dev/cp/output.txt", "w", stdout);
   #endif
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    f();
}
```
</details>
