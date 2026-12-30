# Reverse Partition
[2285D](https://codeforces.com/problemset/problem/2285/D) | Rating: 1800 | Status: solved after contest | `#partition` `#combinatorics`

**Topics**
- [Partition](../Topics/Partition.md): a cut is possible only where both prefix sums are equal
- [Combinatorics](../Topics/Combinatorics.md): choose m-1 boundaries out of x-1

## Problem
Cut the array into m parts so that each part has the same sum in a and in reversed a. Each query adds v to a[i] (only for that query). Count the ways, mod 1e9+7.

## Logic flow
- a part from i to j works if the prefix sums of a and reversed a are equal at both i and j
- let x be the number of places with equal prefix sums. The last one is always equal as both have the same total
- so pick m-1 boundaries out of x-1: `(x-1)C(m-1)`. If x<m answer is 0
- adding v at i only affects the prefix sums between i and its mirror position
    - remove the equal prefix sums in the affected area
    - add the places there where the difference was -v (or v if i is on the right side)
    - if i is the middle element nothing is affected
- for each difference store only the indexes where it is present, then use lower_bound to count in the affected area

## What went wrong
First thought of prefix count for each difference and each index, which is n*n. Storing only the indexes where it is present fixes it.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/158823): same idea.

## My pages
![page 1](../images/2285D-1.png)
![page 2](../images/2285D-2.png)

<details><summary><b>Code</b> (your accepted code, debug lines removed)</summary>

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

void f(vector<ll>&fact){
    long long n;cin>>n;
    ll m;cin>>m;
    ll q;cin>>q;
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    vector<ll>ar=a;
    reverse(ar.begin(),ar.end());
    map<ll,vector<ll>>mp;
    ll dif=0;
    for(int i=0;i<n;i++){
        dif+=(a[i]-ar[i]);
        mp[dif].push_back(i);
    }
    ll ans=0;
    if(mp.find(0)!=mp.end()){
        ans=mp[0].size();
    }
    ll mod=1e9+7;
    for(int k=0;k<q;k++){
        ll i;cin>>i;
        ll v;cin>>v;
        ll aindx=i-1,arindx=n-1-aindx;
        ll t=ans;
        if(aindx<arindx){
            if(mp.find(0)!=mp.end()){
                t-=(lower_bound(mp[0].begin(),mp[0].end(),arindx)-mp[0].begin())-(lower_bound(mp[0].begin(),mp[0].end(),aindx)-mp[0].begin());
            }
            if(mp.find(-v)!=mp.end()){
                t+=(lower_bound(mp[-v].begin(),mp[-v].end(),arindx)-mp[-v].begin())-(lower_bound(mp[-v].begin(),mp[-v].end(),aindx)-mp[-v].begin());
            }
        }else if(aindx>arindx){
            if(mp.find(0)!=mp.end()){
                t-=(lower_bound(mp[0].begin(),mp[0].end(),aindx)-mp[0].begin())-(lower_bound(mp[0].begin(),mp[0].end(),arindx)-mp[0].begin());
            }
            if(mp.find(v)!=mp.end()){
                t+=(lower_bound(mp[v].begin(),mp[v].end(),aindx)-mp[v].begin())-(lower_bound(mp[v].begin(),mp[v].end(),arindx)-mp[v].begin());
            }
        }
        if(t<m){
            cout<<0<<endl;
        }else{
            ll x=fact[t-1];
            x=(x*binpow(fact[m-1],mod-2,mod))%mod;
            x=(x*binpow(fact[t-m],mod-2,mod))%mod;
            cout<<x<<endl;
        }
    }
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
    ll mod=1e9+7;
    for(ll i=1;i<=2*1e5;i++){
        fact.push_back((fact.back()*i)%mod);
    }
    for(int i=0;i<k;i++){
        f(fact);
    }
}
```
</details>
