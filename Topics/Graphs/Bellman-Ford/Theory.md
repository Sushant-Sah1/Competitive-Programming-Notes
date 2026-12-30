# Bellman Ford

[Home](../../../README.md)

## What is it
The shortest distance from one node to all the others, when **weights can be negative**. [Dijkstra](../Dijkstra/Theory.md) doesn't work there. It can also tell if there is a negative cycle.

## How it works
**Relax an edge** u→v with weight w: if dist[u]+w<dist[v], then dist[v]=dist[u]+w. It means going through u is better.

Relax all the edges, in any order, **n-1 times**.

**Why n-1?** A shortest path has at most n-1 edges, as it never needs the same node twice. Each round makes at least one more edge of the path final. So after n-1 rounds all of them are.

**Negative cycle:** a cycle whose total weight is less than 0. Going around it makes the distance smaller each time, so it never stops. So do one more round, the nth one. If anything still becomes smaller, there is a negative cycle.

![distances and a negative cycle](../../../images/bellman.png)

## Template
```cpp
vector<ll> bellmanFord(vector<vector<ll>>&edges,ll src,ll n){   // {u,v,weight}
    vector<ll>dist(n+1,1e18);
    dist[src]=0;
    for(int i=1;i<=n-1;i++){
        for(auto j:edges){
            if(dist[j[0]]!=1e18 && dist[j[0]]+j[2]<dist[j[1]]){
                dist[j[1]]=dist[j[0]]+j[2];
            }
        }
    }
    for(auto j:edges){                // the nth round
        if(dist[j[0]]!=1e18 && dist[j[0]]+j[2]<dist[j[1]]){
            return {-1};              // negative cycle
        }
    }
    return dist;
}
```
TC = O(n*m), much slower than Dijkstra. So use it only when there are negative weights.

**Use case:** src=1, edges in this order: 3→4 (2), 2→3 (-3), 1→2 (5), 1→3 (4)

| round | dist[1] | dist[2] | dist[3] | dist[4] |
|---|---|---|---|---|
| start | 0 | - | - | - |
| 1 | 0 | 5 | 4 | - |
| 2 | 0 | 5 | 2 | 6 |
| 3 | 0 | 5 | 2 | 4 |

This order is a bad one, so all the n-1 = 3 rounds were needed. With a good order it is done earlier.

## Keep in mind
- `dist[u]!=1e18` is needed, else a node which can't be reached would relax others
- it finds only the negative cycles which can be reached from src
- it is for directed graphs. For an undirected one put each edge in both directions. But then a negative edge is already a negative cycle (go and come back), so it only works with weights >=0
