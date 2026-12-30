# Maximum White Subtree
[1324F](https://codeforces.com/problemset/problem/1324/F) | Rating: 1800 | Status: solved

> [!IMPORTANT]
> **Main object:** rerooting. The first dfs gives what comes from the children, the second dfs sends down what comes from the parent. Then every node has the full answer.

<!-- used:start -->
**Used in**
- [Trees / Rerooting](../Topics/Trees/Rerooting/Questions.md#remove-the-childs-part-send-the-rest-down): Remove the child's part, send the rest down
<!-- used:end -->

## Statement
A tree with white (1) and black (0) nodes. For each node v find the max (white-black) among all connected parts which contain v.

n<=2e5

## How to identify
- it is like maximum path sum, but forks are allowed: take every side which gives a positive value
- the answer is needed for **every** node as the root. A dfs from each one is n^2, so rerooting

## Full logic
1. White = +1, black = -1.
2. **If only the root is asked:** value(v) = own + sum of max(0,value(child)). A child with a negative value is just not taken.
3. This is correct only for the root. For the others, the parent's side is missing.
4. **First dfs (dfs1):** thisval[v] = max(0,value(v)), the part coming from below.
5. **Second dfs (dfs2):** go down with pval = what the parent's side can give.
    - ans[cur] = own + sum of thisval of the children (t) + pval
    - for a child i, the "parent's side" is everything of cur **except the child i itself**: max(0,pval+own+t-thisval[i])
6. Subtracting thisval[i] is the main step. Without it the child would count itself two times.

    ![contribution of each child](../images/1324F-1.png)

7. TC = O(n).

**Example:** 1 is connected to 2, 3, 4. Only 3 is white.

| node | own | from children | from parent | ans |
|---|---|---|---|---|
| 1 | -1 | 1 (from 3) | 0 | 0 |
| 2 | -1 | 0 | max(0,-1+1-0)=0 | -1 |
| 3 | 1 | 0 | max(0,-1+1-1)=0 | 1 |
| 4 | -1 | 0 | 0 | -1 |

## Editorial
[Tutorial](https://codeforces.com/blog/entry/74714): the same rerooting.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

ll dfs1(vector<vector<ll>>&adj,vector<ll>&a,vector<ll>&thisval,ll cur, ll par){
    ll val=0;
    if(a[cur]==0){
        val=-1;
    }else{
        val=1;
    }
    for(auto i:adj[cur]){
        if(i!=par){
            val+=dfs1(adj,a,thisval,i,cur);
        }
    }
    thisval[cur]=max(0LL,val);
    return max(0LL,val);
}

void dfs2(vector<vector<ll>>&adj,vector<ll>&a,vector<ll>&ans,vector<ll>&thisval,ll cur, ll par,ll pval){
    ll t=0,curc=0;
    if(a[cur]==0){
        curc+=-1;
    }else{
        curc+=1;
    }
    for(auto i:adj[cur]){
        if(i!=par){
            t+=thisval[i];
        }
    }
    ans[cur]=pval+t+curc;
    for(auto i:adj[cur]){
        if(i!=par){
            dfs2(adj,a,ans,thisval,i,cur,max(0LL,pval+curc+t-thisval[i]));
        }
    }
}

void f(){
    ll n;cin>>n;
    vector<ll>a={9};
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    vector<vector<ll>>adj(n+1);
    for(int i=0;i<n-1;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<ll>ans(n+1,-1),thisval(n+1,-1);
    dfs1(adj,a,thisval,1,-1);
    dfs2(adj,a,ans,thisval,1,-1,0);
    for(int i=1;i<=n;i++){
        cout<<ans[i]<<' ';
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
    f();
}
```
</details>
