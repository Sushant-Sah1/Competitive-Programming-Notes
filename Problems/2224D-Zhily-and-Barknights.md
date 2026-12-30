# Zhily and Barknights
[2224D / 2223B](https://codeforces.com/problemset/problem/2224/D) | Rating: 1600 | Status: to submit | `#precision` `#expectation`

**Topics**
- [Precision](../Topics/Precision.md): compare b_x/b_y with a_j/a_i as pairs, not decimals
- [Expectation](../Topics/Expectation.md): find the expectation of each inverse pair and add

## Problem
`a` is fixed, `b` is shuffled randomly, `c[i]=a[i]*b[i]`. Find the expected number of inversions of c, mod 998244353. n<=2000.

## Logic flow
- for each pair i<j find its chance of being an inversion and add them all
- `a[i]*b[x]>a[j]*b[y]` is the same as `b[x]/b[y]>a[j]/a[i]`
- each ordered pair (b[x],b[y]) comes at (i,j) in (n-2)! out of n! ways
- so store all the b fractions and sort them. For each a[j]/a[i], count the b fractions greater than it with upper_bound
- answer = count*(n-2)!/n!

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
