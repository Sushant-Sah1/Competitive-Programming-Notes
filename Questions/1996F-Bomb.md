# Bomb
[1996F](https://codeforces.com/problemset/problem/1996/F) | Rating: 1900 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** k is 1e9 so we can't take one by one. Search the **value of the last taken element**, then everything above it is calculated by a formula.

<!-- used:start -->
**Used in**
- [Binary Search / Binary Search on the Answer](../Topics/Binary-Search/On-Answer/Questions.md#search-the-value-of-the-last-one-taken): Search the value of the last one taken
<!-- used:end -->

## Statement
Take a[i], add it to the score, then a[i] becomes max(0,a[i]-b[i]). Do it exactly k times. Find the max score.

n<=2e5, k<=1e9

## How to identify
- brute force is a priority queue: take the biggest each time. It is right, but k is too big
- let m be the value of the last taken one. If m is high, few are taken. If m is low, many are taken. **There is a trend**, so binary search on m

## Full logic
1. For a value m, count all the takes with value more than m. From a[i] we get a, a-b, a-2b... while it is >m. That is x = ceil((a-m)/b) takes.
2. Their sum is an AP: x*a-b*(x-1)*x/2.
3. kc = total number of takes, sc = total sum.
4. kc>k: too many, so m has to be higher. Otherwise m is possible, save the answer and try lower.
5. **Ties:** values exactly equal to m are counted separately in ex. If kc<k, we can still take min(k-kc,ex) of them, each gives m.
6. m goes from 1 to max(a). If everything is finished before k, the remaining ones give 0, no problem.
7. TC = O(n log(max a)).

**Example:** a = 5 6 7, b = 2 3 4, k=4. Takes in order: 7 6 5 3 (3 from 5-2, 6-3 or 7-4). m=3: more than 3 are 7 6 5, kc=3. One tie: 3. Total 21.

## What went wrong
- first simulated with a priority queue, TLE
- then the answer was wrong in the case where the search never succeeds, because the initial value was not set for it
- the ties at the border: for m there are too few, and for m-1 there are too many. They have to be counted separately

## Editorial
[Tutorial](https://codeforces.com/blog/entry/131948): same, binary search on the value of the k-th taken one.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void f(){
    long long n;cin>>n;
    ll k;cin>>k;
    vector<ll>a,b;
    ll maxi=LLONG_MIN;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
        maxi=max(maxi,x);
    }
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        b.push_back(x);
    }
    ll ans=0;
    ll l=1,r=maxi;
    while(l<=r){
        ll m=(l+r)/2;
        ll kc=0,sc=0,ex=0;
        for(int i=0;i<n;i++){
            if(a[i]>m){
                ll x=0;
                if((a[i]-m)%b[i]==0){
                    ex++;
                }else{
                    x++;
                }
                x+=(a[i]-m)/b[i];
                kc+=x;
                sc+=(x*a[i])-((((x-1)*(x))/2)*b[i]);
            }else if(a[i]==m){
                ex++;
            }
        }
        if(k>kc){
            ll t=min(k-kc,ex);
            kc+=t;
            sc+=m*t;
        }
        if(kc>k){
            l=m+1;
        }else{
            ans=max(ans,sc);
            r=m-1;
        }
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
    long long k;
    cin>>k;
    for(int i=0;i<k;i++){
        f();
    }
}
```
</details>
