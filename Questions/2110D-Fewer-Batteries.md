# Fewer Batteries
[2110D](https://codeforces.com/problemset/problem/2110/D) | Rating: 1700 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** two wishes against each other: few batteries at the end, but many on the way. Fix the limit with binary search, then take as many as possible under it.

<!-- used:start -->
**Used in**
- [Binary Search / Binary Search on the Answer](../Topics/Binary-Search/On-Answer/Questions.md#fix-the-limit-then-do-the-best-under-it): Fix the limit, then do the best under it
- [Graphs / DP on Graphs and Trees](../Topics/Graphs/DP-on-Graphs/Questions.md#best-value-at-each-node): Best value at each node
<!-- used:end -->

## Statement
A graph with one-way passages from s to t (s<t). A passage needs at least w batteries. At checkpoint v you can take 0 to b[v] batteries, and you keep them all. Reach n from 1 with the least batteries at the end.

n<=2e5, m<=3e5, w, b<=1e9

## How to identify
- we want the minimum at the end, but to pass the edges we want as many as possible. This min and max together means binary search on the answer
- edges go only from smaller to bigger numbers, so there are no cycles and dp works directly in the order 1 to n

## Full logic
1. Fix the limit mid: never have more than mid batteries. If it is possible with mid, it is also possible with more. So binary search.
2. With a fixed limit, more batteries is always better. dp[v] = max batteries at v which is <=mid, and -1 if it can't be reached.
3. dp[1]=min(mid,b[1]).
4. For each edge s→t with weight w: if dp[s]>=w then dp[t]=max(dp[t],min(mid,dp[s]+b[t])).
5. If dp[n]!=-1 then mid is possible, try smaller. The answer is the smallest one.
6. TC = O((n+m)*30).

**Example:** 1→2 (w 1), 2→3 (w 1), b = 2 0 0. mid=1: dp = 1, 1, 1. Possible. Answer 1.

## What went wrong
Tried all the paths with dfs, TLE. dp on a graph isn't something special: it is the same as on an array, but the previous states come from the edges.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/143186): same.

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
    long long m;cin>>m;
    vector<long long>b;
    for(int i=0;i<n;i++){
        long long x;cin>>x;
        b.push_back(x);
    }
    vector<vector<pair<long long,long long>>>adj(n+1);
    for(int i=0;i<m;i++){
        long long s;cin>>s;
        long long t;cin>>t;
        long long w;cin>>w;
        adj[t].push_back({s,w});
    }
    long long ans=LLONG_MAX;
    long long l=1,r=1e9;
    while(l<=r){
        long long mid=(l+r)/2;
        vector<long long>dp(n+1,-1);
        dp[1]=min(mid,b[0]);
        for(int i=2;i<=n;i++){
            for(auto j:adj[i]){
                if(dp[j.first]>=j.second){
                    dp[i]=max(dp[i],min(mid,dp[j.first]+b[i-1]));
                }
            }
        }
        if(dp[n]!=-1){
            ans=min(ans,dp[n]);
            r=mid-1;
        }else{
            l=mid+1;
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
