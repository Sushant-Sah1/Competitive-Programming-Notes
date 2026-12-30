# Cherry Tree
[2184F](https://codeforces.com/problemset/problem/2184/F) | Rating: 1900 | Status: solved

> [!IMPORTANT]
> **Main object:** only the count mod 3 matters, so each node stores just 3 yes/no values. Joining the children is subset sum on remainders.

<!-- used:start -->
**Used in**
- [Maths / Modulo and Remainders](../Topics/Maths/Modulo/Questions.md#only-the-remainder-matters): Only the remainder matters
- [DP / Subset Sum](../Topics/DP/Subset-Sum/Questions.md#only-the-remainder-matters): Only the remainder matters
- [Trees / Tree DFS](../Topics/Trees/DFS/Questions.md#return-only-what-the-parent-needs): Return only what the parent needs
- [Graphs / DP on Graphs and Trees](../Topics/Graphs/DP-on-Graphs/Questions.md#join-the-children): Join the children
<!-- used:end -->

## Statement
Rooted tree (root 1), each leaf has a cherry. Shaking a node drops all the cherries in its subtree. No leaf can be dropped twice. Can you drop all of them such that the number of shaken nodes is a multiple of 3?

n<=2e5

## How to identify
- "is it possible" and a count which must be a multiple of 3, so keep only the remainder
- the choice in one child does not affect the other child, so answer each subtree separately and join them

## Full logic
1. For each node v[r] = is it possible to drop all the cherries of its subtree with (shaken nodes)%3==r.
2. Two choices for a node:
    - **shake it:** then nothing below it can be shaken. Count is 1, so v[1]=true.
    - **don't shake it:** then each child's subtree must be finished on its own.
3. Joining two children: if one can give remainder k and other can give j, then together they can give (j+k)%3. Do this child by child, like adding items one by one in subset sum.
4. Leaf: only choice is to shake it, so only v[1]=true. In the code it has no children so v stays all false, and then v[1]=true is set.
5. Answer is v[0] of the root.

**Example:** root with 3 leaves. Each leaf gives remainder 1, so 1+1+1=3 gives remainder 0, YES. With 2 leaves we get 2 (or 1 by shaking the root), NO.

## What went wrong
WA on test 2 when solving it again: checked leaf with `adj[cur].size()==1`. The root also has size 1 if it has one child, so the root was taken as a leaf. Check `par!=-1` also, or don't check for leaf at all like the code below.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/150033): first method is the same. It also has a second method without dp: start with only the root shaken, and replace a node by its children. This changes the count by (children-1), so only that value mod 3 matters.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

vector<bool>dfs(long long cur,long long par,vector<vector<long long>>&adj){
    vector<bool>v(3,false);
    bool tr=true;
    for(auto i:adj[cur]){
        if(i!=par){
            vector<bool>t=dfs(i,cur,adj);
            if(tr){
                v=t;
                tr=false;
            }else{
                vector<bool>n(3,false);
                for(int j=0;j<3;j++){
                    for(int k=0;k<3;k++){
                        n[(j+k)%3]=(n[(j+k)%3] || (v[k] && t[j]));
                    }
                }
                v=n;
            }
        }
    }
    v[1]=true;
    return v;
}

void f(){
    long long n;cin>>n;
    vector<vector<long long>>adj(n+1);
    for(int i=0;i<n-1;i++){
        long long u;cin>>u;
        long long v;cin>>v;
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<bool>ans=dfs(1,-1,adj);
    if(ans[0]){
        cout<<"Yes"<<endl;
    }else{
        cout<<"No"<<endl;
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
