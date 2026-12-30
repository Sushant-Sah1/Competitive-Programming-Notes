# Maple and Tree Beauty (Easy and Hard)
[2138C1](https://codeforces.com/problemset/problem/2138/C1), [2138C2](https://codeforces.com/problemset/problem/2138/C2) | Rating: 1800, 2000 | Status: solved

> [!IMPORTANT]
> **Main object:** nodes at the same level must have the same value, so each level becomes one item with weight = its size. Then it is just "can some levels add up to this sum", done fast with bitset.

<!-- used:start -->
**Used in**
- [DP / Subset Sum](../Topics/DP/Subset-Sum/Questions.md#two-groups-means-only-one-group-has-to-be-made): Two groups means only one group has to be made
- [DP / Bitset](../Topics/DP/Bitset/Questions.md#subset-sum-in-one-line): Subset sum in one line
- [Trees / Tree BFS (Level by Level)](../Topics/Trees/BFS/Questions.md#same-level-same-value): Same level, same value
- [Problem Solving / Pruning Cases](../Topics/Problem-Solving/Pruning/Questions.md#only-two-possible-answers): Only two possible answers
<!-- used:end -->

## Statement
Label the tree with exactly k zeros and n-k ones. Each leaf gives the string from the root to it. Maximise the longest common subsequence of all these strings.

n<=1000 (easy), n<=2e5 (hard)

## How to identify
- a fixed number of zeros and ones has to be divided into groups, so think of subset sum
- only "possible or not" is needed, so bitset can be used when the constraints are big

## Full logic
1. **(Trees)** The shortest string is of the leaf with the least depth, say dmin. So the answer is at most dmin.
2. **(Trees)** To get dmin, every string must have the same first dmin values. So all the nodes at the same level (till dmin) must have the same value, all 0 or all 1.
3. **(Trees)** So the tree is not needed anymore, only the size of each level till dmin.
4. **(Subset sum)** Some levels get 0 and the rest get 1. The levels with 0 must have total <=k, and the rest must have total <=n-k.
5. **(Subset sum)** Make the total of 0 levels as big as possible but <=k. Then the rest is the smallest.
6. **(Subset sum)** If the rest fits in n-k then the answer is dmin.
7. **(Pruning)** Else the answer is dmin-1, proof below. So there are only 2 possible answers.

## Proof that only 1 level is lost
Go top to bottom and left to right, and colour with 1. When 1 is finished colour with 0. At most 1 level has both 0 and 1, so just remove that level. All the other levels are full, so the answer is at least dmin-1.

**Your drawing** (yellow = 1, green = 0): the yellow ones finish in the middle of the 3rd level. So only this level has both colours, and only this level is lost.

![only the third level has both colours](../images/2138C-1.png)

## Easy and hard
- easy: normal subset sum with `vector<bool>`, O(n*k)
- hard: n is 2e5 so use bitset, `dp=(dp|(dp<<i))`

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

<details><summary><b>Code</b> (easy version, normal subset sum)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;
typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds;
ll dfs(vector<vector<ll>>&adj,ll cur,ll par,ll d,vector<ll>&depths){
    if(d>(ll)depths.size()){
        depths.push_back(0);
    }
    depths[d-1]++;
    ll mini=1e9;
    for(auto i:adj[cur]){
        if(i!=par){
            mini=min(mini,dfs(adj,i,cur,d+1,depths));
        }
    }
    if(mini==1e9){
        return 1;
    }
    return mini+1;
}
void f(){
    long long n;cin>>n;
    ll k;cin>>k;
    vector<vector<ll>>adj(n+1);
    for(int i=2;i<=n;i++){
        ll p;cin>>p;
        adj[p].push_back(i);
        adj[i].push_back(p);
    }
    vector<ll>depths;
    ll md=dfs(adj,1,-1,1,depths);
    ll t=0;
    for(int i=0;i<md;i++){
        t+=depths[i];
    }
    vector<ll>dp(k+1,false);
    dp[0]=true;
    ll maxc=0;
    for(ll i=0;i<md;i++){
        ll v=depths[i];
        for(ll j=k;j>=v;j--){
            if(dp[j-v]){
                dp[j]=dp[j-v];
                maxc=max(maxc,j);
            }
        }
    }
    if((t-maxc)<=(n-k)){
        cout<<md<<endl;
    }else{
        cout<<(md-1)<<endl;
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
