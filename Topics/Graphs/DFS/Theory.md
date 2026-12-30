# Graph DFS

[Home](../../../README.md)

## What is a graph
Nodes and edges. A tree is a special graph. Here cycles are possible, there can be many paths between two nodes, and it doesn't have to be connected.
- **degree:** number of edges of a node. Sum of all degrees = 2*edges
- **directed:** an edge goes only one way. Then there is indegree (coming in) and outdegree (going out). Sum of all indegrees = edges = sum of all outdegrees
- **path:** nodes one after another, each joined to the next by an edge
- **cycle:** a path which comes back to its start, see [Cycle Detection](../Cycle-Detection/Theory.md)
- **DAG:** a directed graph without cycles
- **weighted:** each edge has a cost
- **odd cycle:** if there is a cycle of odd length, a node can be reached in both even and odd number of steps. Without an odd cycle (like in a tree) the parity is fixed

## Taking the input
```cpp
vector<vector<ll>>adj(n+1);
for(int i=0;i<m;i++){
    ll u;cin>>u;
    ll v;cin>>v;
    adj[u].push_back(v);
    adj[v].push_back(u);   // remove this line if directed
}
```

There are 3 ways to store a graph:

![list, matrix and edges](../../../images/graph-store.png)

| Way | Code for an edge u-v with weight w | Used in |
|---|---|---|
| **list** | `adj[u].push_back(v);` or with weights `adj[u].push_back({v,w});` | almost everything |
| **matrix** | `dist[u][v]=w;` takes n*n memory, so only for small n | Floyd Warshall |
| **edges** | `edges.push_back({w,u,v});` | Kruskal, Bellman Ford |

With weights the list is `vector<vector<vector<ll>>>adj(n+1);`

## Template
Go as deep as possible, then come back. There are cycles, so par is not enough. Keep `vis` to not visit a node twice.
```cpp
void dfs(vector<vector<ll>>&adj,vector<bool>&vis,ll cur){
    vis[cur]=true;
    for(auto i:adj[cur]){
        if(!vis[i]){
            dfs(adj,vis,i);
        }
    }
}
```
**Use case:** edges 1-2, 1-3, 2-3, 4-5. dfs from 1 visits 1, 2, 3. 4 and 5 are not visited, they are in another component.

![order of dfs](../../../images/graph-dfs.png)

TC = O(n+m).

## Keep in mind
- mark `vis` as soon as you enter, otherwise a cycle never ends
- in a directed graph don't use the parent at all, only `vis`
- in an undirected graph `vis` is enough to visit everything. The parent is needed only when we have to know where we came from, like in [cycle detection](../Cycle-Detection/Theory.md) and [bridges](../Bridges/Theory.md)
- not connected: start a dfs from each unvisited node, see [Connected Components](../Connected-Components/Theory.md)
