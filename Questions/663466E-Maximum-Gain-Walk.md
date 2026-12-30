# Maximum Gain Walk
[Gym 663466 E](https://codeforces.com/gym/663466/problem/E) | Rating: - | Status: from your code

> [!IMPORTANT]
> **Main object:** each edge is used once (one way) or twice (go and come back). So every node returns two values to its parent.

<!-- used:start -->
**Used in**
- [Trees / Tree DFS](../Topics/Trees/DFS/Questions.md#return-only-what-the-parent-needs): Return only what the parent needs
<!-- used:end -->

## Statement
(From your notes, the page can't be opened anymore.) A tree with values on nodes and costs on edges. Start at s and walk. A node's value is added once, and an edge's cost is paid each time it is used. Find the max gain, you can end anywhere.

## How to identify
- it is similar to maximum path sum: take a child only if it gives a positive value

## Full logic
1. Root the tree at s. The walk goes in some subtrees and comes back, and in the last one it doesn't have to come back.

    ![go and come back, or only go](../images/663466E-1.png)

2. For each node return:
    - **twr:** best if we come back to the parent. The edge is paid twice.
    - **owr:** best if we end somewhere inside. The edge is paid once.
3. At a node, for the round trip: own value + all the children with a positive two way value (`ptw`).
4. For the one way: all the positive two way ones, but one child is used as the last one:
    - a child from ptw: total - its two way + its one way
    - a child whose two way is not positive but the one way is (`ntw`): total + its one way
    - take the best of these
5. Then subtract 2*way for the round trip, and way for the one way.
6. At s nothing is subtracted. The answer = max(twr,owr).

**Example:** s=1 (value 0). 1-2 costs 1 and 2 has 5, 1-3 costs 2 and 3 has 4. Go to 2 and back: 5-2=3. Then to 3 and stay: 4-2=2. Total 5.

## Keep in mind
Be careful with what is returned at the end. The root has no edge above it, so it is a separate return (way==-1).

<details><summary><b>Code</b> (your code, checked with a brute force)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

pair<ll,ll> dfs(vector<vector<pair<ll,ll>>>&adj,vector<ll>&val,ll cur,ll par,ll way){
    vector<pair<ll,ll>>ntw,ptw;
    for(auto i:adj[cur]){
        if(i.first!=par){
            auto [twval,owval]=dfs(adj,val,i.first,cur,i.second);
            if(owval>0){
                if(twval>0){
                    ptw.push_back({twval,owval});
                }else{
                    ntw.push_back({twval,owval});
                }
            }
        }
    }
    ll twr=0;
    for(auto i:ptw){
        twr+=i.first;
    }
    ll owr=0;
    for(auto i:ptw){
        owr=max(owr,twr-i.first+i.second);
    }
    for(auto i:ntw){
        owr=max(owr,twr+i.second);
    }
    twr+=val[cur];
    owr+=val[cur];
    if(way==-1){
        return {twr,owr};
    }
    twr-=2*way;
    owr-=way;
    return {twr,owr};
}

void f(){
    long long n;cin>>n;
    vector<ll>val={-1};
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        val.push_back(x);
    }
    vector<vector<pair<ll,ll>>>adj(n+1);
    for(int i=0;i<n-1;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        ll w;cin>>w;
        adj[u].push_back({v,w});
        adj[v].push_back({u,w});
    }
    ll s;cin>>s;
    auto [twr,owr]=dfs(adj,val,s,-1,-1);
    cout<<max(twr,owr)<<endl;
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
