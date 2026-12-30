# Gas Station
[Gym 106084 J](https://codeforces.com/gym/106084/problem/J) | Rating: - | Status: from your code

> [!IMPORTANT]
> **Main object:** search d. For a fixed d, go from the leaves up and put a station only when it can't be avoided anymore.

<!-- used:start -->
**Used in**
- [Binary Search / Binary Search on the Answer](../Topics/Binary-Search/On-Answer/Questions.md#fix-the-limit-then-do-the-best-under-it): Fix the limit, then do the best under it
- [Trees / Tree DFS](../Topics/Trees/DFS/Questions.md#return-only-what-the-parent-needs): Return only what the parent needs
<!-- used:end -->

## Statement
A tree with road lengths. Put k gas stations on the nodes. A car starts anywhere with a full tank and always goes on the shortest path. Find the least tank size d so that nobody runs out of fuel on any trip.

n<=2e5, l<=1e9

## Full logic
1. If d works, a bigger d also works. So binary search on d. For each d find the least number of stations, and check that it is <=k.
2. d must be at least the longest edge. The upper limit is the sum of all.
3. **Least stations for a fixed d (dfs from the leaves):** each node returns `fin` = how much of the tank is still left for the worst path coming up from its subtree.
    - leaf: d
    - otherwise look at the values of the children, sorted. v[0] and v[1] are the two worst ones
4. Two children can be on one trip (going up from one and down to the other). They have used d-v[0] and d-v[1]. This is fine if (d-v[0])+(d-v[1])<=d, that is v[0]>=d-v[1]. Then fin=v[0].
5. If it isn't fine, a station is needed at this node: st++ and fin=d. Checking the two worst is enough for all the pairs.

    ![fuel left from each child](../images/106084J-node.jpg)

6. Before going up: if the edge to the parent is longer than fin, the car can't cross it. Put a station here, fin=d.
7. Subtract the edge and return it to the parent.
8. It is greedy: putting a station as high as possible (only when needed) covers the most.

Full page: [photo](../images/106084J-1.jpg)

**Example:** edges 1-2 (3), 1-5 (2), 2-3 (3), 2-4 (1), k=1. Answer d=5, with the station at 2.

## What went wrong
First thought that a car can go to a station which is not on its path. It is wrong: the trip is always the shortest path, so only the stations on it count.

![the station is not on the path](../images/106084J-wrong.jpg)

<details><summary><b>Code</b> (your code, passes the samples and a brute force)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

ll dfs(vector<vector<pair<ll,ll>>>&adj,ll d,ll prevr,ll cur,ll par,ll&st){
    vector<ll>v;
    for(auto i:adj[cur]){
        if(i.first!=par){
            v.push_back(dfs(adj,d,i.second,i.first,cur,st));
        }
    }
    ll fin;
    if(v.size()==0){
        fin=d;
    }else if(v.size()==1){
        fin=v[0];
    }else{
        sort(v.begin(),v.end());
        if(v[0]>=(d-v[1])){
            fin=v[0];
        }else{
            st++;
            fin=d;
        }
    }
    if(prevr>fin){
        fin=d;
        st++;
    }
    fin-=prevr;
    return fin;
}

void f(){
    long long n;cin>>n;
    ll k;cin>>k;
    vector<vector<pair<ll,ll>>>adj(n+1);
    ll maxi=0,sum=0;
    for(int i=0;i<n-1;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        ll l;cin>>l;
        adj[u].push_back({v,l});
        adj[v].push_back({u,l});
        maxi=max(maxi,l);
        sum+=l;
    }
    ll l=maxi,r=sum,ans=sum;
    while(l<=r){
        ll m=(l+r)/2;
        ll st=0;
        dfs(adj,m,0,1,-1,st);
        if(st<=k){
            ans=min(ans,m);
            r=m-1;
        }else{
            l=m+1;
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
    f();
}
```
</details>
