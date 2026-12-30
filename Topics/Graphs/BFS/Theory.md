# Graph BFS

[Home](../../../README.md)

## What is it
Visit level by level: first the start, then all at distance 1, then all at distance 2. So in a graph **without weights** it gives the shortest distance.

## Template
```cpp
void bfs(vector<vector<ll>>&adj,vector<bool>&vis,ll cur){
    queue<ll>q;
    vis[cur]=true;
    q.push(cur);
    while(!q.empty()){
        ll x=q.front();
        q.pop();
        for(auto i:adj[x]){
            if(!vis[i]){
                vis[i]=true;
                q.push(i);
            }
        }
    }
}
```
**Use case:** edges 1-2, 1-3, 2-4, 3-4, 4-5. From 1 the order is 1, 2, 3, 4, 5. 4 is pushed only once (by 2), as it is marked before 3 looks at it.

![nodes by distance](../../../images/graph-bfs.png)

## Keep in mind
- mark `vis` when **pushing**, not when taking out. Otherwise the same node is pushed many times.
- with weights use [Dijkstra](../Dijkstra/Theory.md)
