# The Infero Selection Mystery
[Group contest 696453 E](https://codeforces.com/group/NpnwJNnkjM/contest/696453/problem/E) | Rating: - | Status: from your code

> [!IMPORTANT]
> **Main object:** one choice forces the next one, and the chain comes back to the start. So each cycle has only 2 ways.

<!-- used:start -->
**Used in**
- [Maths / Combinatorics](../Topics/Maths/Combinatorics/Questions.md#multiply-the-independent-parts): Multiply the independent parts
- [Graphs / DSU (Disjoint Set)](../Topics/Graphs/DSU/Questions.md#one-choice-decides-the-full-group): One choice decides the full group
<!-- used:end -->

## Statement
a and b are permutations. c[i] is either a[i] or b[i], and c is also a permutation. Some values of c are known, the others are 0. Count the possible c.

n<=1e5

## Full logic
1. If c[i]=a[i], then b[i] is not used here. It must be used somewhere, so at the place j where a[j]=b[i] we must take a[j]. Then b[j] is left, and so on.
2. The chain ends only when it comes back to the first one. So the places are divided in **cycles**, and one choice decides the full cycle.
3. Each cycle has 2 ways: all from a, or all from b.
4. But only 1 way if:
    - a[i]==b[i], a cycle with one element
    - any c in the cycle is already known

    ![the cycles of the example](../images/696453E-1.png)

5. **Finding the cycles:** connect a[i] and b[i] with DSU. Each component of values is a cycle.
6. Answer = 2^(components with size more than 1 and without a known value).

**Example:** a = 1 2 3 4 5 6 7, b = 2 3 1 7 6 5 4, c = 2 0 1 0 0 0 0. Components: {1,2,3} has known values, {4,7} is free, {5,6} is free. Answer 4.

<details><summary><b>Code</b> (your code, passes the samples)</summary>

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
    vector<ll>a,b,c;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        b.push_back(x);
    }
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        c.push_back(x);
    }
    DisjointSet ds(n);
    vector<bool>v(n+1,false);
    for(int i=0;i<n;i++){
        ds.unionBySize(a[i],b[i]);
    }
    for(int i=0;i<n;i++){
        ll x=ds.findUPar(c[i]);
        v[x]=true;
    }
    v[0]=true;
    set<ll>st;
    map<ll,ll>mp;
    for(int i=0;i<=n;i++){
        st.insert(ds.findUPar(i));
        mp[ds.findUPar(i)]++;
    }
    ll ans=1;
    ll mod=1e9+7;
    for(auto i:st){
        if(!v[i] && mp[i]>1){
            ans=(ans*2)%mod;
        }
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
