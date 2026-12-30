# Nimish and Partitioning
[Group contest 696453 J](https://codeforces.com/group/NpnwJNnkjM/contest/696453/problem/J) | Rating: - | Status: not submitted

> [!IMPORTANT]
> **Main object:** `x^x^x=x`. If many parts have the same XOR, join 3 of them into 1 and it still has the same XOR. So checking 2 parts or 3 parts is enough.

<!-- used:start -->
**Used in**
- [Bitwise / XOR](../Topics/Bitwise/XOR/Questions.md#join-parts-which-have-the-same-xor): Join parts which have the same XOR
<!-- used:end -->
- [Partition](../Topics/Partition.md): many parts can be joined, so only 2 or 3 parts have to be checked

## Statement
Tree with a value on each node. Delete at least 1 and at most k-1 edges such that all the components have the same XOR. Is it possible?

2<=k<=n<=1e5, a[i]>=1

## How to identify
"At most k-1 cuts" looks like many cases. Ask: do we really need that many cuts, can it be finished in the least cuts?

## Full logic
1. Let the tree be cut into m parts, each with XOR = x. Then XOR of the whole tree is x taken m times.
2. **m is even:** the whole XOR is 0. And if the whole XOR is 0, then cut **any** one edge: the two parts have XOR p and q with p^q=0, so p=q. So the answer is YES. (k>=2, so 1 cut is always allowed)
3. **m is odd (3,5,7...):** the whole XOR is x. Parts can be joined with their neighbours, and 3 parts joined give x again. So keep joining till only 3 parts are left. It means 2 cuts are enough, and they need k>=3.
4. So for a non zero whole XOR: check if the tree can be cut into 3 parts, each having XOR = whole XOR.
5. **How to check:** dfs from the root. When a subtree has XOR = whole XOR, cut it there (count it and return 0 to the parent). Cutting the smallest subtree first leaves the most for the others.
6. If at least 2 subtrees are cut then YES. The part which remains has XOR = x^x^x = x by itself.

**Example:** values 1 6 4 1 2 with edges 1-2, 2-3, 1-4, 4-5. Whole XOR = 1^6^4^1^2 = 0, so YES.

## What went wrong
First looked at the count of each bit and tried to split them into odd and even sets. It was reaching nowhere, as it does not use the tree at all.

<details><summary><b>Code</b> (written from your logic, passes the samples and a brute force, not submitted)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

ll dfs(ll cur,ll par,vector<vector<ll>>&adj,vector<ll>&a,ll &tr,ll &cnt){
    ll x=a[cur];
    for(auto i:adj[cur]){
        if(i!=par){
            x=x^dfs(i,cur,adj,a,tr,cnt);
        }
    }
    if(x==tr && par!=-1){
        cnt++;
        return 0;
    }
    return x;
}

void f(){
    long long n;cin>>n;
    ll k;cin>>k;
    vector<ll>a(n+1,0);
    ll tr=0;
    for(int i=1;i<=n;i++){
        cin>>a[i];
        tr=tr^a[i];
    }
    vector<vector<ll>>adj(n+1);
    for(int i=0;i<n-1;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    if(tr==0){
        cout<<"YES"<<endl;
        return;
    }
    ll cnt=0;
    dfs(1,-1,adj,a,tr,cnt);
    if(k>=3 && cnt>=2){
        cout<<"YES"<<endl;
    }else{
        cout<<"NO"<<endl;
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
