# Spellbinding Strings
[Group contest 694932 G](https://codeforces.com/group/NpnwJNnkjM/contest/694932/problem/G) | Rating: - | Status: from your code

> [!IMPORTANT]
> **Main object:** letters are nodes and spells are edges. A spell between two letters which are already connected is not needed.

<!-- used:start -->
**Used in**
- [Graphs / DSU (Disjoint Set)](../Topics/Graphs/DSU/Questions.md#skip-the-edges-which-connect-nothing-new): Skip the edges which connect nothing new
- [Graphs / Minimum Spanning Tree](../Topics/Graphs/MST/Questions.md#remove-the-useless-connections): Remove the useless connections
<!-- used:end -->

## Statement
Two strings of the same length. A spell (x,y) lets you change x to y and y to x, any number of times. Buy the least number of spells to make the strings equal, and print them.

n<=1e5

## Full logic
1. At place i, a[i] and b[i] must become the same letter. So they have to be connected by spells.
2. Make an edge a[i]-b[i] for each place.
3. If (a,b) and (a,c) are there then b can already become c, so (b,c) is not needed. It would only make a cycle.

    ![the third edge makes a cycle](../images/694932G-1.png)

4. So keep edges only without a cycle: that is a **spanning tree** of each component. All the costs are equal, so any one works.
5. With DSU: if both letters are already in the same component skip it, otherwise join them and save the pair.

**Example:** abb and dad. a-d is new, b-a is new, b-d is already connected. Answer 2.

<details><summary><b>Code</b> (your code, checked with a brute force)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

class DisjointSet{
    vector<int>parent; 
    vector<int>size; 
public:
    DisjointSet(int n){
        size.resize(n+1,1);
        parent.resize(n+1);
        for(int i=1;i<=n;i++){
            parent[i]=i;
        }
    }
    int findUPar(int node){
        if(node==parent[node]){
            return node;
        }
        return parent[node]=findUPar(parent[node]);
    }
    void unionBySize(int u,int v){
        int ulp_u=findUPar(u);
        int ulp_v=findUPar(v);
        if(ulp_u==ulp_v){
            return;
        }else if(size[ulp_u]<size[ulp_v]){
            parent[ulp_u]=ulp_v;
            size[ulp_v]+=size[ulp_u];
        }else{
            parent[ulp_v]=ulp_u;
            size[ulp_u]+=size[ulp_v];
        }
    }
};
void f(){
    long long n;cin>>n;
    string a;cin>>a;
    string b;cin>>b;
    DisjointSet ds(26);
    vector<pair<char,char>>ans;
    for(int i=0;i<n;i++){
        if(ds.findUPar(a[i]-'a')!=ds.findUPar(b[i]-'a')){
            ds.unionBySize(a[i]-'a',b[i]-'a');
            ans.push_back({a[i],b[i]});
        }
    }
    cout<<ans.size()<<endl;
    for(auto i:ans){
        cout<<i.first<<' '<<i.second<<endl;
    }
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
