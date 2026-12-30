# Test Generator
[2203C](https://codeforces.com/problemset/problem/2203/C) | Rating: 1500 | Status: solved

> [!IMPORTANT]
> **Main object:** `a&m==a` means a can only use the bits of m. With n numbers, each bit of m can be used at most n times. Fix n, then take from the highest bit.

<!-- used:start -->
**Used in**
- [Bitwise / Bitwise Basics](../Topics/Bitwise/Basics/Questions.md#each-allowed-bit-can-be-used-at-most-n-times): Each allowed bit can be used at most n times
- [Binary Search / Binary Search on the Answer](../Topics/Binary-Search/On-Answer/Questions.md#search-the-answer-check-it-from-the-biggest-part): Search the answer, check it from the biggest part
<!-- used:end -->

## Statement
Given s and m. Make an array with sum s such that `a[i]&m==a[i]` for each element. Find the minimum length, or -1.

s,m<=1e18

## How to identify
- minimum length, and if n numbers work then n+1 also work (just add a 0). So binary search on the answer.
- `a&m==a` is "a is a submask of m"

## Full logic
1. Each a[i] uses only bits of m, and each bit at most once. So with n numbers every bit of m can be used 0 to n times in total.
2. So the question becomes: can s be written as a sum of the bits of m, each used at most n times?
3. For a fixed n go from the highest bit to the lowest, and take each bit as many times as possible: `min(n,sum/i)`.
4. If something is left at the end then n is too small.
5. Binary search the smallest n from 1 to s. If no n works print -1.

**Why taking the most of the highest bit is correct:** every bigger bit is a multiple of the smaller ones. If we take one less of a bigger bit, the smaller bits have to cover that same amount, and it needs more of them. So it never helps.

**Example:** s=13, m=5 (bits 4 and 1).
- n=2: 4 twice, left 5, then 1 twice, left 3. Not possible.
- n=3: 4 three times, left 1, then 1 once, left 0. Answer 3.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/151612): same idea. It sees it as breaking a bit into two of the next lower bit when it can't be used.

<details><summary><b>Code</b> (your accepted code, renamed the inner m to mid)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void f(){
    long long s;cin>>s;
    ll m;cin>>m;
    ll ans=LLONG_MAX;
    vector<ll>a;
    ll t=m,p=1;
    while(t>0){
        if(t%2==1){
            a.push_back(p);
        }
        p=p*2;
        t=t/2;
    }
    reverse(a.begin(),a.end());
    ll l=1,r=s;
    while(l<=r){
        ll mid=(l+r)/2;
        ll sum=s;
        for(auto i:a){
            ll k=min(mid,(sum/i));
            sum-=k*i;
        }
        if(sum>0){
            l=mid+1;
        }else{
            ans=min(ans,mid);
            r=mid-1;
        }
    }
    if(ans==LLONG_MAX){
        cout<<-1<<endl;
    }else{
        cout<<ans<<endl;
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
    for(int i=0;i<k;i++){
        f();
    }
}
```
</details>
