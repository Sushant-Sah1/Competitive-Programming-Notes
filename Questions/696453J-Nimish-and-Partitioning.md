# Nimish and Partitioning
[Group contest 696453 J](https://codeforces.com/group/NpnwJNnkjM/contest/696453/problem/J) | Rating: - | Status: from your code

> [!IMPORTANT]
> **Main object:** `x^x^x=x`. If many parts have the same XOR, join 3 of them into 1 and it still has the same XOR. So checking 2 parts or 3 parts is enough.

<!-- used:start -->
**Used in**
- [Bitwise / XOR](../Topics/Bitwise/XOR/Questions.md#join-parts-which-have-the-same-xor): Join parts which have the same XOR
- [Problem Solving / Partition Problems](../Topics/Problem-Solving/Partition/Questions.md#the-whole-array-tells-the-value): The whole array tells the value
- [Problem Solving / Partition Problems](../Topics/Problem-Solving/Partition/Questions.md#join-the-parts): Join the parts
<!-- used:end -->

## Statement
Tree with a value on each node. Delete at least 1 and at most k-1 edges such that all the components have the same XOR. Is it possible?

2<=k<=n<=1e5, a[i]>=1

## How to identify
"At most k-1 cuts" looks like many cases. Ask: do we really need that many cuts, can it be finished in the least cuts?

## Full logic
1. Let the tree be cut into m parts, each with XOR = x. Then XOR of the whole tree is x taken m times.
2. **m is even:** the whole XOR is 0. And if the whole XOR is 0, then cut **any** one edge: the two parts have XOR p and q with p^q=0, so p=q. So the answer is YES. (k>=2, so 1 cut is always allowed)
3. **m is odd (3,5,7...):** the whole XOR is x. Parts can be joined with their neighbours, and 3 parts joined give x again. So keep joining till only 3 parts are left. It means 2 cuts are enough, and they need k>=3.

    ![three parts become one](../images/696453J-1.png)

4. So for a non zero whole XOR: check if the tree can be cut into 3 parts, each having XOR = whole XOR (call it X).
5. **How to check:** dfs from the root. Each node returns true if somewhere in its subtree (or itself) there is a subtree with XOR = X. After all the children are done, a[cur] becomes the XOR of its whole subtree. Then:
    - **2 or more children return true:** two separate subtrees can be cut, so YES
    - **exactly 1 child returns true** and a[cur] is 0: cut the one inside (X). What remains in cur's subtree is 0^X = X, so cut above cur also. YES
    - **no child returns true:** return true only if a[cur]==X
6. In both YES cases, the part which remains with the root has XOR = X^X^X = X by itself.

**Example:** values 1 6 4 1 2 with edges 1-2, 2-3, 1-4, 4-5. Whole XOR = 1^6^4^1^2 = 0, so YES.

## What went wrong
First looked at the count of each bit and tried to split them into odd and even sets. It was reaching nowhere, as it does not use the tree at all.

<details><summary><b>Code</b> (your code, passes the samples and a brute force)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

bool dfs(vector<vector<ll>>&adj,vector<ll>&a,ll cur,ll par,ll netxor,bool&ans){
    ll c=0;
    for(auto i:adj[cur]){
        if(i!=par){
            bool tr=dfs(adj,a,i,cur,netxor,ans);
            if(tr){
                c++;
            }
        }
    }
    for(auto i:adj[cur]){
        if(i!=par){
            a[cur]^=a[i];
        }
    }
    if(c>=2){
        ans=true;
        return true;
    }else if(c==1){
        if(a[cur]==0){
            ans=true;
        }
        return true;
    }else{
        if(a[cur]==netxor){
            return true;
        }
        return false;
    }
}

void f(){
    long long n;cin>>n;
    ll k;cin>>k;
    vector<ll>a(n+1);
    ll netxor=0;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a[i+1]=x;
        netxor^=x;
    }
    vector<vector<ll>>adj(n+1);
    for(int i=0;i<n-1;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    if(netxor==0){
        cout<<"Yes"<<endl;
        return;
    }else{
        if(k==2){
            cout<<"No"<<endl;
            return;
        }
        bool ans=false;
        dfs(adj,a,1,-1,netxor,ans);
        if(ans){
            cout<<"Yes"<<endl;
            return;
        }else{
            cout<<"No"<<endl;
            return;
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
