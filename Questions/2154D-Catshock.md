# Catshock
[2154D](https://codeforces.com/problemset/problem/2154/D) | Rating: 1900 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** in a tree, all the ways to reach a node have the same parity of steps. So we always know where the cat **can't** be.

<!-- used:start -->
**Used in**
- [Greedy / Constructive Algorithms](../Topics/Greedy/Constructive/Questions.md#know-what-is-surely-safe): Know what is surely safe
- [Trees / Tree Observations and Construction](../Topics/Trees/Observation/Questions.md#alternate-the-levels): Alternate the levels
- [Trees / Tree Observations and Construction](../Topics/Trees/Observation/Questions.md#remove-the-leaves-first): Remove the leaves first
<!-- used:end -->

## Statement
A cat is at node 1 of a tree. Instruction `1`: the cat moves to any adjacent node (stays if there is none). Instruction `2 u`: destroy node u, the cat must not be there, and two of these can't be in a row. Give at most 3n instructions so that the cat surely ends at node n.

n<=2e5

## Full logic
1. At the end only node n should be left, with the cat on it. So destroy all the other nodes.
2. **Order:** root the tree at n, and always destroy a **leaf**. Then the rest stays connected, and the cat is always in the part with n. In dfs from n, destroy a node after all its children.
3. **Is the cat on this node?** We can't know exactly where it is, but after mc moves it can only be at a node whose distance from 1 has the same parity as mc.
    - different parity: it surely isn't here, destroy it
    - same parity: it may be here. Do one more `1`, now the parity is different, and destroy it

    ![colour by parity, remove leaves first](../images/2154D-1.png)

    This works because a tree has no odd cycle. In a graph with an **odd cycle**, the same node can be reached in both even and odd steps.

4. The dfs is from n, so we have the distance d from n and not from 1. If dist(1,n) is even, both have the same parity for every node, otherwise the opposite. That is `tr`.
5. After every `2` add a `1`, because two `2` can't be together.
6. So each node uses at most 3 instructions: 1, 2, 1. Total <=3(n-1).

**Example:** 1-2-3, n=3. dist(1,3)=2, even.
- node 1: d=2, mc=0, same parity, may be here. `1`, `2 1`, `1`. Now mc=2.
- node 2: d=1, mc=2, different. `2 2`, `1`.

The cat goes 1→2→3 and stays.

## What went wrong
First destroyed the nodes which are not on the path from 1 to n in the order of a queue. They were not always leaves, so the tree was cut and the cat could be left in the wrong part. Destroying in dfs order from n solves both things together.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/147471): same, parity and leaves first.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

ll dfsini(vector<vector<ll>>&adj,ll cur,ll par){
    if(cur==adj.size()-1){
        return 0;
    }
    for(auto i:adj[cur]){
        if(i!=par){
            ll x=dfsini(adj,i,cur);
            if(x!=-1){
                return x+1;
            }
        }
    }
    return -1;
}

void dfs(vector<vector<ll>>&adj,ll cur,ll par,ll&mc,ll d,bool tr,vector<vector<ll>>&ans){
    for(auto i:adj[cur]){
        if(i!=par){
            dfs(adj,i,cur,mc,d+1,tr,ans);
        }
    }
    if(par==-1){
        return;
    }
    if(((d%2)==(mc%2))==tr){
        ans.push_back({1});
        mc++;
    }
    ans.push_back({2,cur});
    ans.push_back({1});
    mc++;
}

void f(){
    long long n;cin>>n;
    vector<vector<ll>>adj(n+1);
    for(int i=0;i<n-1;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    ll mc=0;
    ll x=dfsini(adj,1,-1);
    bool tr=((x%2)==0);
    vector<vector<ll>>ans;
    dfs(adj,n,-1,mc,0,tr,ans);
    cout<<ans.size()<<endl;
    for(auto i:ans){
        for(auto j:i){
            cout<<j<<' ';
        }
        cout<<endl;
    }
    cout<<endl;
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
