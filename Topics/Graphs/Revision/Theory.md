# Graph Revision

[Home](../../../README.md)

All of graphs on one page, to go over quickly after reading the topics. Open a topic if you don't remember it. Words and types of graphs are in the [introduction](../Intro/Theory.md).

## 1. Go through a graph
| | Uses | Remember |
|---|---|---|
| [BFS](../BFS/Theory.md) | queue, vis | level by level, so the shortest distance when all edges are equal |
| [DFS](../DFS/Theory.md) | recursion, vis | go deep, calculate when coming back |
| [Connected components](../Connected-Components/Theory.md) | one traversal from each unvisited node | number of starts = number of components |

## 2. Check something
| Question | Undirected | Directed |
|---|---|---|
| [Is there a cycle?](../Cycle-Detection/Theory.md) | neighbour is visited and is not the parent | neighbour is visited and **on the current path**, or topological sort gives less than n nodes |
| [2 groups possible?](../Bipartite/Theory.md) | give opposite colours. Fails only if there is an odd cycle | |

## 3. Which shortest path?
| Graph | Use | TC | Negative weights |
|---|---|---|---|
| all edges equal | [BFS](../BFS/Theory.md) | n+m | |
| directed, no cycle | [Topological order](../Topological-Sort/Theory.md) | n+m | fine |
| weights >=0 | [Dijkstra](../Dijkstra/Theory.md) | m*log m | **no** |
| negative weights | [Bellman Ford](../Bellman-Ford/Theory.md) | n*m | fine, also finds a negative cycle |
| every node to every node, small n | [Floyd Warshall](../Floyd-Warshall/Theory.md) | n^3 | fine, also finds a negative cycle |

## 4. Order and connection
| Topic | In one line |
|---|---|
| [Topological sort](../Topological-Sort/Theory.md) | u before v for each edge u→v, only without a cycle. bfs: take indegree 0. dfs: push in a stack when finished |
| [DSU](../DSU/Theory.md) | are u and v in the same group, and join groups. Smaller one under the bigger one |
| [MST](../MST/Theory.md) | n-1 edges with the least sum. **Kruskal:** smallest edge first, skip if same group (DSU). **Prim:** grow from one node with a priority queue |
| [SCC](../SCC/Theory.md) | directed, everyone reaches everyone. dfs with finishing order, reverse the edges, dfs again from the last finished |
| [Bridges](../Bridges/Theory.md) | edge whose removal breaks the graph: low[child] > tin[cur] |
| [Articulation points](../Articulation-Points/Theory.md) | node whose removal breaks the graph: low[child] >= tin[cur], and the starting node needs 2 dfs children |

## 5. Easy to mix up
- **parent or path:** parent check is only for undirected graphs, path check for directed ones
- **when to mark visited:** in bfs when pushing. In Prim and Dijkstra when taking out, as a better one may come later
- **bridge or articulation point:** `>` for the bridge, `>=` for the point
- **Kruskal or Dijkstra:** MST makes the **total** smallest, Dijkstra makes the distance **from the start** smallest. The two trees can be different
- **Floyd Warshall:** via is the outer loop
- **undirected edges in Bellman Ford and Floyd Warshall:** put both directions, and only when weights are >=0
