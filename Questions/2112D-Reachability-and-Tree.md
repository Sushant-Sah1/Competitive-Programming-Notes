# Reachability and Tree
[2112D](https://codeforces.com/problemset/problem/2112/D) | Rating: 1700 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** don't aim for n directly. First get n-1 pairs (easy), then see what gives exactly one more.

<!-- used:start -->
**Used in**
- [Greedy / Constructive Algorithms](../Topics/Greedy/Constructive/Questions.md#start-from-the-special-place): Start from the special place
- [Trees / Tree Observations and Construction](../Topics/Trees/Observation/Questions.md#special-nodes-leaves-and-degree-2): Special nodes: leaves and degree 2
- [Trees / Tree Observations and Construction](../Topics/Trees/Observation/Questions.md#alternate-the-levels): Alternate the levels
- [Problem Solving / Problem Solving Techniques](../Topics/Problem-Solving/Techniques/Questions.md#get-close-first-then-fix-the-difference): Get close first, then fix the difference
<!-- used:end -->

## Statement
Give a direction to each edge of a tree, so that exactly n ordered pairs (u,v) have a path from u to v.

n<=2e5

## Full logic
1. Every edge always gives 1 pair. So there are at least n-1.
2. **Exactly n-1:** no path of length 2 should exist. So each node has either all its edges going out, or all coming in, alternately.
3. **One more:** we need exactly one path of length 2: a → mid → b.
4. If mid has x edges in and y edges out, it makes x*y paths. For exactly one, x=y=1. So **mid must have degree 2**.
5. No node of degree 2: No.
6. Otherwise start from mid. One neighbour points to mid, and mid points to the other one:
    - the neighbour a, which points to mid, has all its edges going out
    - the neighbour b, which gets from mid, has all its edges coming in
    - from there alternate in both sides, so no other path of length 2 is made

    ![one node of degree 2 in the middle](../images/2112D-1.png)

7. In the code `in[i]` has the nodes to which i points. `tr` tells if cur is the type with all edges coming in.

**Example:** edges 1-2, 2-4, 1-3, 3-5. mid=1: 3→1→2, 3→5, 4→2. Pairs: 4 edges and (3,2) = 5.

## What went wrong
- first tried to get n directly by moving the arrows around, going nowhere
- then alternated everything and flipped one edge near a leaf. It is only a special case and failed. The general one is to start at the node of degree 2.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/144148): same.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void dfs(vector<vector<ll>>&adj,vector<vector<ll>>&in,ll cur,ll par,bool tr){
    for(auto i:adj[cur]){
        if(tr){
            in[i].push_back(cur);
        }
        if(i!=par){
            dfs(adj,in,i,cur,!tr);
        }
    }
}

void f(){
    long long n;cin>>n;
    vector<vector<ll>>adj(n+1),in(n+1),out(n+1);
    for(int i=0;i<n-1;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        adj[v].push_back(u);
        adj[u].push_back(v);
    }
    bool tr=false;
    for(int i=1;i<=n;i++){
        if(adj[i].size()==2){
            tr=true;
            dfs(adj,in,adj[i][0],i,true);
            in[adj[i][1]].push_back(i);
            dfs(adj,in,adj[i][1],i,false);
            break;
        }
    }
    if(!tr){
        cout<<"No"<<endl;
        return;
    }
    cout<<"Yes"<<endl;
    for(int i=1;i<=n;i++){
        for(auto j:in[i]){
            cout<<i<<' '<<j<<endl;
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
    for(int i=0;i<k;i++){
        f();
    }
}
```
</details>
