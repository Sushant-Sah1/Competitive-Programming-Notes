# Reverse Partition
[2285D](https://codeforces.com/problemset/problem/2285/D) | Rating: 1800 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** don't think of the parts, think of where a cut is allowed. A cut is allowed only where the prefix sums of a and reversed a are equal.

<!-- used:start -->
**Used in**
- [Maths / Combinatorics](../Topics/Maths/Combinatorics/Questions.md#choose-the-places-then-multiply): Choose the places, then multiply
- [Problem Solving / Partition Problems](../Topics/Problem-Solving/Partition/Questions.md#find-the-allowed-cut-places): Find the allowed cut places
<!-- used:end -->

## Statement
Cut the array into m parts so that each part has the same sum in a and in reversed a. Each query adds v to a[i] (only for that query). Count the ways, mod 1e9+7.

## How to identify
- cut an array and each part has a condition on sums: prefix sums
- count the ways to cut: find the allowed cut places, then choose from them

## Full logic
1. If the first part ends at i, then prefix sums of a and reversed a must be equal at i. Then the same for the next part, and so on. So **every cut must be at a place where both prefix sums are equal**, and any such places work.

    ![equal prefix sums at the cuts](../images/2285D-cut.jpg)

2. Let x be the number of places with equal prefix sums. The last index is always one, as both have the same total, and it is always the end of the last part.
3. So pick the other m-1 cuts from x-1 places: `(x-1)C(m-1)`. If x<m the answer is 0.

    ![choose m-1 from x-1](../images/2285D-count.jpg)

4. Store the difference dif = prefix(a)-prefix(reversed a) at each index. Equal means dif=0. In a map keep for each difference the list of indexes where it is.
5. **Query:** adding v at i also adds v in the reversed array at the mirror n-1-i. So dif changes only from the smaller one of these till just before the other. After both, it is the same again.
    - i is before its mirror: dif increases by v in this area
    - i is after its mirror: dif decreases by v in this area
    - i is the middle: nothing changes

    ![the three cases of a query](../images/2285D-change.jpg)

6. New x = x - (zeros in the area) + (places in the area with dif=-v, or dif=v for the second case).
7. The lists are sorted, so counting in an area is 2 lower_bounds. TC = O((n+q) log n).

    ![lower bound on the lists](../images/2285D-lists.jpg)

Full pages: [page 1](../images/2285D-1.png), [page 2](../images/2285D-2.png)

## What went wrong
First thought of prefix count for each difference and each index, which is n*n. Storing only the indexes where it is present fixes it.

![only the indexes where it is present](../images/2285D-wrong.jpg)

## Editorial
[Tutorial](https://codeforces.com/blog/entry/158823): same idea.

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
