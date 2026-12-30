# Price Tags
[2144D](https://codeforces.com/problemset/problem/2144/D) | Rating: 1800 | Status: solved

> [!IMPORTANT]
> **Main object:** for each x, don't go over the items. Go over the **new prices**. There are only C/x of them, and in total it is C log C.

<!-- used:start -->
**Used in**
- [Problem Solving / Pruning Cases](../Topics/Problem-Solving/Pruning/Questions.md#loop-over-results-not-items): Loop over results, not items
<!-- used:end -->

## Statement
Choose x>1, every price c becomes ceil(c/x). Old price tags can be used again, and each new tag costs y. Income = sum of new prices - y*(tags printed). Find the max.

n, c<=2e5, y<=1e9

## How to identify
- dp, greedy and binary search don't fit. The answer isn't increasing or decreasing with x
- then think of a clever brute force: try every x, and make each one cheap

## Full logic
1. Any x bigger than the max price makes everything 1, so x till 2e5 is enough.
2. For one x, the new price is j when (j-1)*x < c <= j*x. The number of such items comes from the prefix count: `coinc[j*x]-coinc[(j-1)*x]`. Call it tags.
3. They give tags*j to the income.
4. We already have mp[j] old tags with the price j. So we print only tags-min(mp[j],tags), each costs y.
5. j goes from 1 to ceil(2e5/x). Over all x it is 2e5*(1/2+1/3+...), about 2e5*12. Fine.

**Example:** 50 150 50 148 150, y=51, x=3. New: 17 50 17 50 50. Two old 50 tags are used, 3 are printed. 184-153 = 31.

## What went wrong
First used a map for the counts and it was too slow. The prices are till 2e5, so a normal frequency vector works and is much faster.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/146474): same.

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
    long long y;cin>>y;
    vector<long long>c;
    for(int i=0;i<n;i++){
        long long x;cin>>x;
        c.push_back(x);
    }
    vector<long long>coinc(2*1e6+1,0);
    vector<long long>mp(2*1e6+1,0);
    for(auto i:c){
        coinc[i]++;
        mp[i]++;
    }
    for(int i=1;i<=2*1e6;i++){
        coinc[i]+=coinc[i-1];
    }
    long long ans=LLONG_MIN;
    for(long long i=2;i<=2*1e5;i++){
        long long t=0;
        for(long long j=1;j<=((2*1e5+i-1)/i);j++){
            long long tags=coinc[j*i]-coinc[(j-1)*i];
            t+=tags*j;
            long long avail=min(mp[j],tags);
            t-=y*(tags-avail);
        }
        ans=max(ans,t);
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
