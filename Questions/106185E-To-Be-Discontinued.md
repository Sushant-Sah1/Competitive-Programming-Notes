# To Be Discontinued
[Gym 106185 E](https://codeforces.com/gym/106185/problem/E) | Rating: - | Status: from your code

> [!IMPORTANT]
> **Main object:** turn the closing time of each route into "this planet must be visited at or before time t". Then sort by the deadline.

<!-- used:start -->
**Used in**
- [Trees / Tree DFS](../Topics/Trees/DFS/Questions.md#return-only-what-the-parent-needs): Return only what the parent needs
<!-- used:end -->

## Statement
A tree of planets. Each route has a last boarding time e, and takes 1 unit of time. You can jump to any already visited planet in no time. You start at planet 1 at time 0. Can you take all the routes in time? Print the order.

n<=1000

## Full logic
1. Jumping is free, so every new planet needs exactly 1 unit. We visit one new planet at each time, and its parent has to be visited before it.
2. **Deadline of a planet:** the route to it must be boarded at time <=e, so it is reached at time <=e+1.
3. But its children also have deadlines. If a child must be reached at time t, this one must be reached at time t-1 or before.
4. So deadline = min(e+1, min over the children(deadline-1)). One dfs from the leaves.

    ![deadlines in the first sample](../images/106185E-1.png)

5. Sort by deadline. The planet at place i is reached at time i, so i<=deadline is needed for all.
6. The parent always has a smaller deadline than the child, so it always comes before it. The order is valid.

**Example:** 7 hangs on 5 with e=2, so its deadline is 3. Then 5 has 2, and 2 (parent of 5) has 1. So the order begins with 2 5 7.

## What went wrong
In the first version the list was sorted after each return of the dfs. It is enough to sort once at the end.

<details><summary><b>Code</b> (your code, passes the samples and a brute force)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

ll dfs(vector<vector<pair<ll,ll>>>&adj,ll cur,ll par,vector<pair<ll,ll>>&v,ll t){
    for(auto i:adj[cur]){
        if(i.first!=par){
            t=min(t,dfs(adj,i.first,cur,v,i.second+1));
        }
    }
    v.push_back({t,cur});
    return t-1;
}

void f(ll n){
    vector<vector<pair<ll,ll>>>adj(n+1);
    for(int i=2;i<=n;i++){
        ll p;cin>>p;
        ll e;cin>>e;
        adj[i].push_back({p,e});
        adj[p].push_back({i,e});
    }
    vector<pair<ll,ll>>v;
    dfs(adj,1,-1,v,0);
    sort(v.begin(),v.end());
    for(int i=0;i<n;i++){
        if(i>v[i].first){
            cout<<"no"<<endl;
            return;
        }
    }
    cout<<"yes"<<endl;
    for(int i=1;i<n;i++){
        cout<<v[i].second<<' ';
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
    while(true){
        ll n;cin>>n;
        if(n==0){
            break;
        }
        f(n);
    }
}
```
</details>
