# Graph DFS

[Home](../../../README.md)

New to graphs? Read the [introduction](../Intro/Theory.md) first.

## What is it
Go as deep as possible, then come back and try the next neighbour. Recursion does the coming back by itself.

A graph can have cycles, so knowing the parent is not enough. Keep `vis` to not visit a node twice.

## Template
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
