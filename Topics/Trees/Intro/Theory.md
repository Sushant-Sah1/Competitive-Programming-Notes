# Introduction to Trees

[Home](../../../README.md)

## What is a tree
n nodes, all connected, with no cycle. It is a special [graph](../../Graphs/Intro/Theory.md).
- it always has n-1 edges
- there is only 1 path between any 2 nodes, so it is also the shortest
- the distance between 2 nodes doesn't depend on the root
- all the ways of walking from u to v have the same parity of steps

## Words to know
![words of a tree](../../../images/tree-words.png)

| Word | Meaning | In the picture |
|---|---|---|
| **root** | the node on top. If it isn't given, we can choose any (mostly 1) | 1 |
| **parent, child** | the node just above, the nodes just below | 2 is the parent of 4 and 5 |
| **leaf** | a node without children | 4, 6, 7 |
| **ancestor** | everyone on the way up to the root | of 7: 5, 2, 1 |
| **subtree of u** | u and everything below it | of 2: 2, 4, 5, 7 |
| **depth (level)** | number of edges from the root | of 7: 3 |
| **height** | depth of the deepest node | 3 |

## Shapes
![line, star and binary tree](../../../images/tree-shapes.png)

- **line and star** are the two extremes. Always check an idea on both.
- **binary tree:** each node has at most 2 children, left and right
- **binary search tree:** a binary tree where everything on the left is smaller than the node, and everything on the right is bigger

## Taking the input
**Edges are given:** n-1 lines with u and v. We don't know who is the parent, so put both ways.
```cpp
vector<vector<ll>>adj(n+1);
for(int i=0;i<n-1;i++){
    ll u;cin>>u;
    ll v;cin>>v;
    adj[u].push_back(v);
    adj[v].push_back(u);
}
```
**Parents are given:** p2, p3 ... pn, the root is 1.
```cpp
vector<vector<ll>>adj(n+1);
for(int i=2;i<=n;i++){
    ll p;cin>>p;
    adj[p].push_back(i);
    adj[i].push_back(p);
}
```
**In LeetCode** the root is given, and each node has `root->left` and `root->right` (NULL if there is none).

## How to think
Bring the question down to **the root of each subtree**: take the values from each child, find the value of this node, and return it to the parent. It is the same as recursion.

Tree questions are mostly: [dfs](../DFS/Theory.md), [bfs](../BFS/Theory.md), [construction or an observation](../Observation/Theory.md), or interactive.
