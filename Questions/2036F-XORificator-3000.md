# XORificator 3000
[2036F](https://codeforces.com/problemset/problem/2036/F) | Rating: 1900 | Status: solved

> [!IMPORTANT]
> **Main object:** XOR of 0 to n is known in O(1). To leave out some numbers, XOR them one more time and they cancel.

<!-- used:start -->
**Used in**
- [Bitwise / XOR From 0 To n](../Topics/Bitwise/XOR-0-to-n/Questions.md#remove-the-bad-numbers-by-xoring-them-again): Remove the bad numbers by XORing them again
<!-- used:end -->

## Statement
Given l, r, i, k. Find the XOR of all x in [l,r] such that `x%(2^i)!=k`.

10^4 queries, r<=1e18, i<=30, 0<=k<2^i

## How to identify
- r is 1e18, so it has to be a formula
- mod is a power of 2, so `x%(2^i)` is just the last i bits of x

## Full logic
1. Answer = (XOR of all numbers in [l,r]) ^ (XOR of the bad numbers in [l,r]). Bad ones appear twice, so they cancel.
2. XOR of l to r = `xorn(r)^xorn(l-1)`. Same trick for the bad numbers, so we only need "XOR of bad numbers from 0 to n".
3. Bad numbers have last i bits equal to k. They are `k, 2^i+k, 2*2^i+k, ...`, so in bits it is `0|k, 1|k, 2|k, ...`. The upper part goes 0,1,2,...
4. Let there be c bad numbers from 0 to n:
    - upper part: XOR of 0 to c-1, shifted by i, so `xorn(c-1)<<i`
    - last i bits: k is XORed c times, so it is k if c is odd and 0 if c is even
5. Counting c: 0 to n has n+1 numbers. Each full block of 2^i numbers has one bad number. The left over part has one more if its size is at least k+1.

**Example:** l=2, r=28, i=3, k=7. Bad numbers from 0 to 28 are 7,15,23, so c=3.
- upper part: `xorn(2)<<3` = 3<<3 = 24
- last bits: c is odd so 7
- XOR of bad numbers = 31, and 7^15^23 = 31

## Editorial
[Tutorial](https://codeforces.com/blog/entry/135849): same idea.

<details><summary><b>Code</b> (your accepted logic, the repeated parts for r and l-1 moved into functions)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

ll xorn(ll n){
    if(n%4==0){
        return n;
    }else if(n%4==1){
        return 1;
    }else if(n%4==2){
        return n+1;
    }else{
        return 0;
    }
}

// xor of bad numbers from 0 to n
ll badxor(ll n,ll i,ll k){
    ll p=1LL<<i;
    ll c=(n+1)/p;
    ll left=(n+1)-p*c;
    if(left>=(k+1)){
        c++;
    }
    if(c==0){
        return 0;
    }
    ll ans=(xorn(c-1)<<i);
    if(c%2==1){
        ans=ans^k;
    }
    return ans;
}

void f(){
    ll l;cin>>l;
    ll r;cin>>r;
    ll i;cin>>i;
    ll k;cin>>k;
    ll ans=xorn(r)^xorn(l-1);
    ans=ans^badxor(r,i,k)^badxor(l-1,i,k);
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
    for(int i=0;i<k;i++){
        f();
    }
}
```
</details>
