# Floyd Warshall

[Home](../../../README.md)

## What is it
The shortest distance from **every node to every other node** (multi source shortest path). Negative weights are fine, and it can find a negative cycle.

## How to think
The path u→v can go directly, or through some other node `via`. So try every node as via, one by one:

`dist[u][v]=min(dist[u][v],dist[u][via]+dist[via][v])`

After via=1 the paths can use node 1 in the middle, after via=2 they can use 1 and 2, and so on. At the end all are allowed.

![going through via](../../../images/floyd.png)

## Template
dist[u][v] = weight of the edge, 0 if u==v, 1e18 if there is no edge.
```cpp
void floydWarshall(vector<vector<ll>>&dist,ll n){
    for(int via=1;via<=n;via++){
        for(int u=1;u<=n;u++){
            for(int v=1;v<=n;v++){
                if(dist[u][via]!=1e18 && dist[via][v]!=1e18){
                    dist[u][v]=min(dist[u][v],dist[u][via]+dist[via][v]);
                }
            }
        }
    }
}
```
TC = O(n^3), so n should be around 400 to 500. SC = O(n^2).

**Use case:** 1→2 (3), 2→3 (2), 1→3 (10), 3→1 (1)

| | start | via 1 | via 2 | via 3 |
|---|---|---|---|---|
| 1→3 | 10 | 10 | **5** (1→2→3) | 5 |
| 2→1 | - | - | - | **3** (2→3→1) |
| 3→2 | - | **4** (3→1→2) | 4 | 4 |

**Negative cycle:** at the end, if dist[u][u]<0 for some u. Going from u to u should cost 0.

## Keep in mind
- **via is the outer loop.** With via inside, some paths are missed
- if there are no negative weights, Dijkstra from each node is O(n*m*log m). It is better when the edges are few. With about n^2 edges, Floyd Warshall is better, and much shorter to write
- undirected: fill both dist[u][v] and dist[v][u]. With a negative edge it is already a negative cycle
- if two edges join the same nodes, keep the smaller one

## What to look for
- n is small (a few hundred) and distances between many pairs are asked
