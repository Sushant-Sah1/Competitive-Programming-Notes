# Maple and Tree Beauty (Easy and Hard)
[2138C1](https://codeforces.com/problemset/problem/2138/C1), [2138C2](https://codeforces.com/problemset/problem/2138/C2) | Rating: 1800, 2000 | Status: solved | `#trees` `#knapsack` `#pruning`

**Topics**
- [Trees](../Topics/Trees.md): group the nodes at the same level
- [Knapsack](../Topics/Knapsack.md): check which level sizes add up to k, bitset for the hard version
- [Pruning](../Topics/Pruning.md): answer can only be dmin or dmin-1

## Problem
Label the tree with exactly k zeros and n-k ones. Each leaf gives the string from root to it. Maximise the longest common subsequence of all these strings.

## Logic flow
- the least length string is of the leaf with least depth, so the answer is at most dmin
- all the nodes at the same level (till dmin) must have the same value, all 0 or all 1
- so it becomes knapsack: pick levels with total as big as possible but <=k for one value
- if the rest of the levels fit in n-k then answer is dmin, else dmin-1

## Why only 1 level is removed
Go top to bottom and left to right and colour with 1. When 1 is finished colour with 0. At most 1 level has both 0 and 1, so just remove that level.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/146172): same idea.

<details><summary><b>Code</b> (your accepted hard version, unused lines removed)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

const ll MAXK = 2*1e5+1;

ll dfs(vector<vector<ll>>&adj,ll cur,ll par,ll d,vector<ll>&depth){
    if(depth.size()<d){
        depth.push_back(1);
    }else{
        depth[d-1]++;
    }
    ll mind=LLONG_MAX;
    for(auto i:adj[cur]){
        if(i!=par){
            mind=min(mind,dfs(adj,i,cur,d+1,depth));
        }
    }
    if(mind==LLONG_MAX){
        return d;
    }else{
        return mind;
    }
}

void f(){
    long long n;cin>>n;
    ll k;cin>>k;
    vector<vector<ll>>adj(n+1);
    for(int i=0;i<n-1;i++){
        ll x;cin>>x;
        adj[i+2].push_back(x);
        adj[x].push_back(i+2);
    }
    vector<ll>depth;
    ll mind=dfs(adj,1,-1,1,depth);
    while(depth.size()>mind){
        depth.pop_back();
    }
    ll tr=0;
    for(auto i:depth){
        tr+=i;
    }
    bitset<MAXK>dp;
    dp[0]=1;
    for(auto i:depth){
        dp=(dp|(dp<<i));
    }
    ll maxic=0;
    for(ll i=0;i<=k;i++){
        if(dp[i]){
            maxic=i;
        }
    }
    if((tr-maxic)<=(n-k)){
        cout<<mind<<endl;
    }else{
        cout<<(mind-1)<<endl;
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
