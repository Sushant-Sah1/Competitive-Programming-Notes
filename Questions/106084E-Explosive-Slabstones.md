# Explosive Slabstones Rearrangement
[Gym 106084 E](https://codeforces.com/gym/106084/problem/E) | Rating: - | Status: from your code, gave up in the contest

> [!IMPORTANT]
> **Main object:** Dijkstra with **max in place of sum**. The cost of a path is the biggest slab on it.

<!-- used:start -->
**Used in**
- [Graphs / Dijkstra (Shortest Path)](../Topics/Graphs/Dijkstra/Questions.md#max-in-place-of-sum): Max in place of sum
<!-- used:end -->

## Statement
An n x m garden with slabs 1 to k on some cells. All the slabs must leave a given rectangle, by shifting to empty cells and never two on one cell. The cost is the biggest index which was moved. Find the least cost, or -1.

n, m<=500

## Full logic
1. To take one slab out of the rectangle we need one empty cell outside. All the slabs on the path between them shift by one step towards the empty cell. So the empty place comes inside the rectangle, and all the slabs of that path were moved.
2. The cost of a path = the biggest index on it. We want the least such cost for each empty cell.

    ![the first sample](../images/106084E-1.png)

3. **Dijkstra:** start from all the cells of the rectangle with cost 0. Going to a next cell: cost = max(cost,slab of that cell). The first time a cell is taken from the priority queue with a smaller value, it is final, as max never decreases along a path.
4. Take the costs of all the empty cells outside and sort them. We need `req` of them = the number of slabs in the rectangle.
5. If there are fewer than req empty cells: -1.
6. The slabs of the rectangle must be moved anyway. So the answer = max(biggest slab inside, the req-th smallest cost).

**Example:** first sample. The rectangle has slabs 1 and 2, so req=2. The cheapest empty cells cost 0 and 4. Answer 4.

<details><summary><b>Code</b> (your code, passes the samples)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void f(){
    ll n;cin>>n;
    ll m;cin>>m;
    ll k;cin>>k;
    vector<vector<ll>>grid(n+1,vector<ll>(m+1,0)),dp(n+1,vector<ll>(m+1,LLONG_MAX));
    for(int i=1;i<=k;i++){
        ll x;cin>>x;
        ll y;cin>>y;
        grid[x][y]=i;
    }
    priority_queue<vector<ll>,vector<vector<ll>>,greater<vector<ll>>>pq;
    ll u1;cin>>u1;
    ll v1;cin>>v1;
    ll u2;cin>>u2;
    ll v2;cin>>v2;
    ll req=0;
    ll ans=0;
    for(int i=u1;i<=u2;i++){
        for(int j=v1;j<=v2;j++){
            pq.push({0,i,j});
            ans=max(ans,grid[i][j]);
            if(grid[i][j]!=0){
                req++;
            }
        }
    }
    while(!pq.empty()){
        vector<ll>vec=pq.top();
        pq.pop();
        ll v=vec[0],i=vec[1],j=vec[2];
        if(dp[i][j]>v){
            dp[i][j]=v;
            if(i-1>0) pq.push({max(grid[i-1][j],v),i-1,j});
            if(i+1<=n) pq.push({max(grid[i+1][j],v),i+1,j});
            if(j-1>0) pq.push({max(grid[i][j-1],v),i,j-1});
            if(j+1<=m) pq.push({max(grid[i][j+1],v),i,j+1});
        }
    }
    priority_queue<ll,vector<ll>,greater<ll>>pqv;
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            if(grid[i][j]==0 && !((i>=u1 && i<=u2) && (j>=v1 && j<=v2))){
                pqv.push({dp[i][j]});
            }
        }
    }
    if(pqv.size()<req){
        cout<<-1<<endl;
        return;
    }
    while(!pqv.empty() && req>0){
        req--;
        ans=max(ans,pqv.top());
        pqv.pop();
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
