# Dijkstra (Shortest Path)

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
The shortest distance from one node to all the others, when the edges have weights. It works for directed and undirected graphs, but not with negative weights.

## How to think
Keep all the nodes we can reach in a priority queue with the smallest distance on top. Take the smallest one. Nothing can reach it cheaper anymore, since every other way is already longer. So it is final, and push its neighbours.

## Template
```cpp
vector<ll> dijkstra(vector<vector<vector<ll>>>&adj,ll src,ll n){   // adj[u] has {v,weight}
    vector<ll>dist(n+1,-1);
    priority_queue<vector<ll>,vector<vector<ll>>,greater<vector<ll>>>pq;   // {distance,node}
    pq.push({0,src});
    while(!pq.empty()){
        vector<ll>x=pq.top();
        pq.pop();
        if(dist[x[1]]==-1 || dist[x[1]]>x[0]){
            dist[x[1]]=x[0];
            for(auto i:adj[x[1]]){
                pq.push({x[0]+i[1],i[0]});
            }
        }
    }
    return dist;   // -1 = can't be reached
}
```
TC = O(m log m).

**Use case:** 1-2 (4), 1-3 (1), 3-2 (2), 2-4 (5), src=1.

![final distances](../../../images/dijkstra.png)

| taken | final | pushed |
|---|---|---|
| {0,1} | dist[1]=0 | {4,2} {1,3} |
| {1,3} | dist[3]=1 | {2,1} {3,2} |
| {2,1} | already 0 | |
| {3,2} | dist[2]=3 | {7,1} {5,3} {8,4} |
| {4,2} | already 3 | |
| ... | | |
| {8,4} | dist[4]=8 | |

## Not only the sum
The cost of a path can be anything which **never gets smaller** when the path becomes longer. Like the biggest edge on it: push `max(x[0],i[1])` in place of the sum.

It can also start from many nodes at once: push all of them with 0.

## Keep in mind
- **why no negative weights:** "nothing can reach it cheaper anymore" is not true then, as a longer way can become cheaper later. With a negative cycle it never ends. Use [Bellman Ford](../Bellman-Ford/Theory.md)
- all edges equal: [BFS](../BFS/Theory.md) is enough. Directed without cycles: [topological order](../Topological-Sort/Theory.md)
- the visited or parent check isn't needed, a worse distance is just skipped
- always use the smallest first priority queue: `greater<vector<ll>>`

## Ideas and their questions
<!-- ideas:start -->
- [Max in place of sum](Questions.md#max-in-place-of-sum): Explosive Slabstones Rearrangement
<!-- ideas:end -->
