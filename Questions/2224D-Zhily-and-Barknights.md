# Zhily and Barknights
[2224D / 2223B](https://codeforces.com/problemset/problem/2224/D) | Rating: 1600 | Status: not submitted

> [!IMPORTANT]
> **Main object:** expected total = sum of the chance of each pair. The chance needs comparing fractions, so keep them as pairs {num,den} and never as decimals.

<!-- used:start -->
**Used in**
- [Maths / Expected Value](../Topics/Maths/Expectation/Questions.md#add-the-chance-of-each-pair): Add the chance of each pair
- [Maths / Precision](../Topics/Maths/Precision/Questions.md#compare-fractions-as-pairs): Compare fractions as pairs
- [Stack and Set / Inversion Count](../Topics/Stack-and-Set/Inversion-Count/Questions.md#expected-inversions): Expected inversions
<!-- used:end -->

## Statement
`a` is fixed, `b` is shuffled randomly, `c[i]=a[i]*b[i]`. Find the expected number of inversions of c, mod 998244353.

n<=2000

## How to identify
- "expected number of" something made of pairs: linearity of expectation, solve one pair at a time
- the condition of a pair has 4 values. Separate the fixed ones (a) from the random ones (b), which gives fractions

## Full logic
1. Expected inversions = add the chance of being an inversion for each pair i<j. It works even if the pairs depend on each other.
2. For a pair, i gets b[x] and j gets b[y]. It is an inversion if a[i]*b[x]>a[j]*b[y].
3. Move the random part to one side: `b[x]/b[y]>a[j]/a[i]`.
4. After a random shuffle, each ordered pair (x,y) with x!=y comes at (i,j) in (n-2)! out of n! ways. The same for all, so we only have to **count** how many ordered pairs satisfy it.
5. Make all n*(n-1) fractions b[x]/b[y] as pairs {b[x],b[y]} and sort them. Compare p/q with r/s by `p*s<r*q`, all are positive.
6. For each a[j]/a[i], count the b fractions greater than it: size - upper_bound.
7. Add for all i<j. Answer = count*(n-2)!/n!, and the division is done with binpow as it is mod a prime.
8. n=1 has no pairs, so 0.
9. TC = O(n^2 log n).

**Example:** a = 1 2, b = 1 3. One pair, a[j]/a[i]=2. The b fractions are 1/3 and 3/1, only 3 is greater than 2. So 1*(0!)/(2!) = 1/2.

## What went wrong
- **6 May, TLE on test 3:** counted the distinct arrangements with factorials for every fraction. Also 1/2 and 2/4 became the same key in the map, so one was skipped (would be WA)
- **4 Dec, TLE on test 3:** the logic was right. Most likely the map with n*n pairs and binpow inside the n*n loop were too slow

## Editorial
[Tutorial](https://codeforces.com/blog/entry/153567): same idea, with 2 pointers in place of upper_bound.

<details><summary><b>Code</b> (your 4 Dec code, map replaced by a vector and binpow moved out of the loop. Not submitted yet)</summary>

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

bool cmp(pair<ll,ll>a,pair<ll,ll>b){
    return a.first*b.second<a.second*b.first;
}

void f(vector<ll>&fact){
    long long n;cin>>n;
    vector<ll>a;
    vector<ll>b;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        b.push_back(x);
    }
    if(n==1){
        cout<<0<<endl;
        return;
    }
    ll mod=998244353;
    vector<pair<ll,ll>>bf;
    for(int i=0;i<n;i++){
        for(int j=i+1;j<n;j++){
            bf.push_back({b[i],b[j]});
            bf.push_back({b[j],b[i]});
        }
    }
    sort(bf.begin(),bf.end(),cmp);
    ll ans=0;
    for(int i=0;i<n;i++){
        for(int j=i+1;j<n;j++){
            pair<ll,ll>x={a[j],a[i]};
            ll indx=upper_bound(bf.begin(),bf.end(),x,cmp)-bf.begin();
            ans+=((ll)bf.size()-indx);
        }
    }
    ans=ans%mod;
    ans=(ans*fact[n-2])%mod;
    ans=(ans*binpow(fact[n],mod-2,mod))%mod;
    cout<<ans<<endl;
}

int main(){ 
   #ifndef ONLINE_JUDGE
       freopen("C:/dev/cp/input.txt", "r", stdin);
       freopen("C:/dev/cp/output.txt", "w", stdout);
   #endif
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    long long k;
    cin>>k;
    vector<ll>fact={1};
    ll mod=998244353;
    for(ll i=1;i<=2000;i++){
        fact.push_back((fact.back()*i)%mod);
    }
    for(int i=0;i<k;i++){
        f(fact);
    }
}
```
</details>
