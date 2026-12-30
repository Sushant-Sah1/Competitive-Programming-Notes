# Introduction to Graphs

[Home](../../../README.md)

## What is a graph
**Nodes** (points) joined by **edges** (lines). Nodes can be cities, people or states of a game, and an edge says that two of them are related. Usually n = number of nodes and m = number of edges.

## Words to know
| Word | Meaning |
|---|---|
| **neighbour (adjacent)** | a node joined to this one by an edge |
| **path** | nodes one after another, each joined to the next by an edge |
| **cycle** | a path which comes back to its start without using an edge again |
| **component** | a biggest group of nodes where everyone can reach everyone |
| **degree** | number of edges of a node |
| **indegree, outdegree** | in a directed graph: edges coming in, edges going out |
| **weight** | cost or length of an edge |

## Types of graphs
![types of graphs](../../../images/graph-types.png)

| Type | Meaning | Read more |
|---|---|---|
| **undirected** | an edge u-v works both ways | |
| **directed** | an edge u→v goes only from u to v. For both ways we need u→v and v→u | |
| **unweighted** | all edges are equal | [BFS](../BFS/Theory.md) for the shortest path |
| **weighted** | each edge has a cost | [Dijkstra](../Dijkstra/Theory.md), [MST](../MST/Theory.md) |
| **connected** | there is a path between any 2 nodes. If not, it has many components | [Connected Components](../Connected-Components/Theory.md) |
| **cyclic, acyclic** | with a cycle, without a cycle | [Cycle Detection](../Cycle-Detection/Theory.md) |
| **DAG** | directed and without a cycle | [Topological Sort](../Topological-Sort/Theory.md) |
| **tree** | undirected, connected and without a cycle. It has n-1 edges | [Introduction to Trees](../../Trees/Intro/Theory.md) |
| **bipartite** | nodes can be split in 2 groups, and every edge goes from one group to the other | [Bipartite](../Bipartite/Theory.md) |

One graph can be many of these, like directed + weighted + acyclic.

## Degree
![degree, and in and out degree](../../../images/graph-degree.png)

- undirected: **sum of all degrees = 2*m**, as each edge is counted at both of its ends. Here 2+2+3+1 = 8 = 2*4
- directed: **sum of indegrees = sum of outdegrees = m**. Here 0+1+2+1 = 4 and 2+1+1+0 = 4

With an adjacency list, the degree (or outdegree) of u is `adj[u].size()`.

## Taking the input
n and m, then m lines with u and v.
```cpp
vector<vector<ll>>adj(n+1);      // n+1 as nodes start from 1
for(int i=0;i<m;i++){
    ll u;cin>>u;
    ll v;cin>>v;
    adj[u].push_back(v);
    adj[v].push_back(u);         // remove this line if directed
}
```
With weights:
```cpp
vector<vector<vector<ll>>>adj(n+1);
for(int i=0;i<m;i++){
    ll u;cin>>u;
    ll v;cin>>v;
    ll w;cin>>w;
    adj[u].push_back({v,w});
    adj[v].push_back({u,w});     // remove this line if directed
}
```

## 3 ways to store a graph
![list, matrix and edges](../../../images/graph-store.png)

| Way | Code for an edge u-v with weight w | Memory | Used in |
|---|---|---|---|
| **list** | `adj[u].push_back({v,w});` | n+m | almost everything |
| **matrix** | `dist[u][v]=w;` | n*n, only for small n | [Floyd Warshall](../Floyd-Warshall/Theory.md) |
| **edges** | `edges.push_back({w,u,v});` | m | [Kruskal](../MST/Theory.md), [Bellman Ford](../Bellman-Ford/Theory.md) (as {u,v,w}) |

## Keep in mind
- read if the graph is **directed or not**, and **weighted or not**. It decides which algorithm works
- it may not be connected, so start from every node which is not visited
- there can be a self loop (u-u) or many edges between the same 2 nodes, if the question doesn't say no
- **odd cycle:** if there is a cycle of odd length, a node can be reached in both even and odd number of steps. Without an odd cycle (like in a tree) the parity is fixed
