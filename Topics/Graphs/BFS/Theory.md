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

## General shape of any BFS
x in the queue can have more states than only the node, like the length of the path till here. Then the questions to ask are always the same:
```
take x out of the queue
is this state still useful?          (shortest path: is its length equal to the stored one?)
    for each neighbour:
        make the next state          (new length = length + edge)
        is the next state useful?    (is it smaller than the stored one?)
            store it and push it
```
In the simple one above, "useful" is just "not visited". The same shape works for trees, and [Dijkstra](../Dijkstra/Theory.md) is this with a priority queue.

DFS has the same three places: check the state after entering, go to the neighbours, and calculate after coming back from them.

## Keep in mind
- not connected: go through every node, and start a bfs from each one which is not visited, see [Connected Components](../Connected-Components/Theory.md)
- mark `vis` when **pushing**, not when taking out. Otherwise the same node is pushed many times.
- with weights use [Dijkstra](../Dijkstra/Theory.md)
