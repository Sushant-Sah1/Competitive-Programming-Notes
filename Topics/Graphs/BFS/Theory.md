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

## Shortest distance when all edges are equal
Keep `dist` in place of `vis`, with -1 for not visited. A neighbour is 1 more than the current node.
```cpp
vector<ll> bfsDist(vector<vector<ll>>&adj,ll src,ll n){
    vector<ll>dist(n+1,-1);
    queue<ll>q;
    dist[src]=0;
    q.push(src);
    while(!q.empty()){
        ll x=q.front();
        q.pop();
        for(auto i:adj[x]){
            if(dist[i]==-1){
                dist[i]=dist[x]+1;
                q.push(i);
            }
        }
    }
    return dist;     // -1 = can't be reached
}
```
**Use case:** on the graph above from 1: dist = 0 1 1 2 3.

TC = O(n+m).

**Why the first value is already the best:** the queue always has the smaller distances first. So a node is first reached by the shortest way, and it never has to be changed. [Dijkstra](../Dijkstra/Theory.md) needs a priority queue to get this same order, here it comes by itself.

**Two checks are not needed here** (unlike other shortest paths):
- the parent: its distance is already smaller, so it is never changed
- comparing the distance in the queue with the stored one: the stored one never changes after it is set, so only the node is kept in the queue

To start from many nodes at once, push all of them with distance 0.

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
