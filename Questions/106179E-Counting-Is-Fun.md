# Counting Is Fun
[Gym 106179 E](https://codeforces.com/gym/106179/problem/E) | Rating: - | Status: solved after contest

> [!IMPORTANT]
> **Main object:** exactly c = (at least c) - (at least c+1). And when choices overlap, fix one point (the lowest edge) and choose the rest from the others.

<!-- used:start -->
**Used in**
- [Maths / Combinatorics](../Topics/Maths/Combinatorics/Questions.md#exactly-from-at-least): Exactly from at least
- [Maths / Combinatorics](../Topics/Maths/Combinatorics/Questions.md#fix-one-point-so-that-nothing-overlaps): Fix one point so that nothing overlaps
<!-- used:end -->

## Statement
A tree with n nodes. Give the edges the labels 1 to n-1 in any order. You start at node 1 with x=1, you can't cross the edge with label x, and you can increase x by 1 at cost 1. You have to visit all nodes and come back. f = least cost. Count the labellings with f exactly c, mod 998244353.

sum of n<=2e5

## Full logic
1. If 1 and 2 are on different branches, first visit everything not behind edge 1, then increase x once and pass edge 1. Edge 2 was already passed, so cost is only 1.
2. So to be blocked again, edge 2 must be on the **same path from the root** as edge 1:
    - below edge 1: after crossing 1, edge 2 blocks
    - above edge 1: while coming back, edge 2 blocks
3. The same for 3, 4... So for a cost of at least c, the labels 1 to c are all on one path from the root, and each new label is above all the earlier ones or below all of them. Like root | 4 1 2 3 | leaf.

    ![labels 4 1 2 3 on one path](../images/106179E-1.png)

4. Number of such orders: 1 has one way, and every next label has 2 ways. So **2^(c-1)**.
5. **Choosing the c edges:** if we choose from every leaf's path, two leaves share the common part and it is counted twice. So fix the **lowest** chosen edge. If it has d edges above it, the other c-1 are chosen from those d: `dC(c-1)`. Every set has exactly one lowest edge, so nothing is counted twice.
6. The other n-1-c edges get the remaining labels in any order: (n-1-c)!.
7. This only makes sure that the cost is **at least** c, because label c+1 may also continue the pattern. So answer = g(c)-g(c+1), and g(c+1)=0 when c=n-1.
8. In the code the dfs carries `edgetoroot` = d for the edge above the current node. The root has -1, so it is skipped.

**Example:** star with 4 edges, c=1. g(1) = each edge as the lowest: 4*1*1*3! = 24. g(2) needs one more edge above it, 0. Answer 24.

## What went wrong
Chose c nodes from each leaf's path. Two leaves can choose the same edges from the common path, so it was counted many times. Fixing the lowest one solves it.

## Keep in mind
- counting "exactly" is hard, "at least" is easy: subtract
- (a-b+mod)%mod, the difference can be negative

<details><summary><b>Code</b> (your code, passes the samples)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

long long binpow(long long a, long long b, long long m) {
    a %= m;
    long long res = 1;
    while (b > 0) {
        if (b & 1)
            res = res * a % m;
        a = a * a % m;
        b >>= 1;
    }
    return res;
}

void dfs(vector<vector<ll>>&adj,vector<ll>&factorial,ll cur,ll par,ll c,ll&permu,ll&ans,ll edgetoroot){
    ll mod=998244353;
    if(edgetoroot>=(c-1)){
        ll x=factorial[edgetoroot];
        ll n=(ll)adj.size()-1;
        x=(x*binpow(factorial[c-1],mod-2,mod))%mod;
        x=(x*binpow(factorial[edgetoroot-c+1],mod-2,mod))%mod;
        x=(x*permu)%mod;
        x=(x*factorial[n-1-c])%mod;
        ans=(ans+x)%mod;
    }
    for(auto i:adj[cur]){
        if(i!=par){
            dfs(adj,factorial,i,cur,c,permu,ans,edgetoroot+1);
        }
    }
}

void f(vector<ll>&factorial){
    ll n;cin>>n;
    ll c;cin>>c;
    vector<vector<ll>>adj(n+1);
    for(int i=0;i<n-1;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    ll permu=1,mod=998244353;
    for(int i=0;i<(c-1);i++){
        permu=(permu*2)%mod;
    }
    ll ansc=0,ansc1=0;
    dfs(adj,factorial,1,-1,c,permu,ansc,-1);
    if(c==n-1){
        ansc1=0;
    }else{
        permu=(permu*2)%mod;
        dfs(adj,factorial,1,-1,c+1,permu,ansc1,-1);
    }
    cout<<((ansc-ansc1+mod)%mod)<<endl;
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
    vector<ll>factorial={1};
    ll p=1,mod=998244353;
    for(ll i=1;i<=2*1e5;i++){
        p=(p*i)%mod;
        factorial.push_back(p);
    }
    for(int i=0;i<k;i++){
        f(factorial);
    }
}
```
</details>
