# Wildflower
[2117F](https://codeforces.com/problemset/problem/2117/F) | Rating: 1800 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** a leaf has sum 1 or 2, so there can be at most 2 leaves. Then the tree is a line, or a line which splits once.

<!-- used:start -->
**Used in**
- [Maths / Combinatorics](../Topics/Maths/Combinatorics/Questions.md#multiply-the-independent-parts): Multiply the independent parts
- [Trees / Tree DFS](../Topics/Trees/DFS/Questions.md#return-only-what-the-parent-needs): Return only what the parent needs
- [Trees / Tree Observations and Construction](../Topics/Trees/Observation/Questions.md#special-nodes-leaves-and-degree-2): Special nodes: leaves and degree 2
<!-- used:end -->

## Statement
Rooted tree (root 1). Give each node 1 or 2 so that all the subtree sums are different. Count the ways.

n<=2e5

## Full logic
1. The sum of a leaf is its own value, 1 or 2. With 3 leaves two are equal: answer 0.
2. **1 leaf:** the tree is a line. The sum always increases going up, so everything works: 2^n.
3. **2 leaves:** there is one node where two branches join, with lengths a<=b. Let d=b-a.
    - the leaves must be 1 and 2
    - the next ones: the branch of 1 has 1+x and the branch of 2 has 2+y. If x=1 it is equal to 2, already used. So x=2, sum 3. Then y can't be 1, so y=2, sum 4. So **everything is 2 while both branches go on**: one has 1 3 5..., and the other has 2 4 6...
    - when the shorter one ends, the longer one goes on alone for d nodes
4. The d nodes of the longer branch:
    - its leaf is 2 (it is the bigger one now): all d are free, 2^d
    - its leaf is 1 (it is behind by 1): the next one must be 2 to cross the other, then the rest is free, 2^(d-1)

    ![two branches, a=2 and b=4](../images/2117F-1.png)

5. From the joining node to the root everything is free: 2^(n-a-b).
6. Answer = (2^d+2^(d-1))*2^(n-a-b). If d=0: both choices of leaves give 1, so 2*2^(n-a-b).

**Example:** 1-2, 2-3-8, 2-4-5-6-7. a=2, b=4, d=2: (4+2)*2^2 = 24.

## What went wrong
Forgot to take mod inside the loops which make the powers, so they overflowed.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/143362): same.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

ll dfs(vector<vector<ll>>&adj,ll cur, ll par,ll&ans,ll&ex){
    vector<ll>v;
    ll maxi=0;
    for(auto i:adj[cur]){
        if(i!=par){
            ll x=dfs(adj,i,cur,ans,ex);
            maxi=max(x,maxi);
            v.push_back(x);
        }
    }
    if(v.size()==2){
        ll rem=abs(v[0]-v[1]);
        ll mod=1e9+7,p=1;
        for(int i=0;i<rem;i++){
            p=(p*2)%mod;
        }
        ans=p;
        p=1;
        for(int i=0;i<(rem-1);i++){
            p=(p*2)%mod;
        }
        ans=(ans+p)%mod;
        ex=(ll)adj.size()-1-(v[0]+v[1]);
    }
    return maxi+1;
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
    ll leaf=0;
    for(int i=2;i<=n;i++){
        if(adj[i].size()==1){
            leaf++;
        }
    }
    if(leaf>2){
        cout<<0<<endl;
        return;
    }
    ll ans=-1,ex=n;
    dfs(adj,1,-1,ans,ex);
    ll mod=1e9+7;
    if(ans==-1){
        ll p=1;
        for(int i=0;i<ex;i++){
            p=(p*2)%mod;
        }
        ans=p;
    }else{
        ll p=1;
        for(int i=0;i<ex;i++){
            p=(p*2)%mod;
        }
        ans=(ans*p)%mod;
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
