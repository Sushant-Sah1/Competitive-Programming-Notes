# Root was Built by Love, Broken by Destiny
[2127D](https://codeforces.com/problemset/problem/2127/D) | Rating: 1800 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** no crossing means the graph is a tree with one main path, and everything else is a leaf attached to it. Then only the order of the leaves can change.

<!-- used:start -->
**Used in**
- [Maths / Combinatorics](../Topics/Maths/Combinatorics/Questions.md#multiply-the-independent-parts): Multiply the independent parts
- [Trees / Tree Observations and Construction](../Topics/Trees/Observation/Questions.md#special-nodes-leaves-and-degree-2): Special nodes: leaves and degree 2
<!-- used:end -->

## Statement
Put n houses on the two sides of a river, in a line on each side. m bridges are given, each has to connect houses on opposite sides, and bridges can't cross. The graph is connected. Count the arrangements.

n, m<=2e5

## Full logic
1. **No cycle:** a cycle drawn between two lines always crosses. The graph is connected, so it must be a tree: m=n-1, otherwise 0.
2. **At most 2 neighbours which are not leaves:** the neighbours of a node are in a line on the other side. If one in the middle has another bridge, that bridge would cross one of the outer ones. So only the first and the last neighbour can be a non-leaf.
3. So the non-leaves make one path, and the leaves hang on it.

![page](../images/2127D-1.png)

4. **Count:**
    - the leaves of a node are between its two path neighbours, in any order: (number of leaf neighbours)! for each node
    - if there are at least 2 non-leaves, the path can be flipped left to right: *2. With one non-leaf, the flip is already inside its factorial
    - the two sides of the river can be swapped: *2

**Example:** 1-2, 1-3, 3-4, 3-5. Non-leaves 1 and 3. 1!*2!*2*2 = 8.

## What went wrong
WA with a dfs version: `mod` was 1e+7 by mistake in place of 1e9+7, and some leaves were counted wrongly. Counting the leaf neighbours of each node with simple loops is easier than dfs, there is no parent to take care of.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/145357): same.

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
    ll m;cin>>m;
    vector<vector<ll>>adj(n+1);
    for(int i=0;i<m;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    if(m!=n-1){
        cout<<0<<endl;
        return;
    }
    vector<bool>leaf(n+1,false);
    for(int i=1;i<=n;i++){
        if(adj[i].size()==1){
            leaf[i]=true;
        }
    }
    bool tr=false;
    vector<ll>cl(n+1,0),cnl(n+1,0);
    for(int i=1;i<=n;i++){
        for(auto j:adj[i]){
            if(leaf[j]){
                cl[i]++;
            }else{
                cnl[i]++;
                if(cnl[i]>2){
                    cout<<0<<endl;
                    return;
                }
            }
        }
        if(!leaf[i] && cnl[i]>0){
            tr=true;
        }
    }
    ll ans=1,mod=1e9+7;
    for(int i=1;i<=n;i++){
        ll p=1;
        for(int j=1;j<=cl[i];j++){
            p=(p*j)%mod;
        }
        ans=(ans*p)%mod;
    }
    if(tr){
        ans=(ans*2)%mod;
    }
    ans=(ans*2)%mod;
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
