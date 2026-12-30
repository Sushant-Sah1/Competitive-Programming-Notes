# Connected Components

[Home](../../../README.md)

## What is it
A component is a biggest group of nodes where everyone can reach everyone. A graph which is not connected has many of them.

## Template
Go through each node, and if it isn't visited, one traversal from it covers its full component.
```cpp
vector<bool>vis(n+1);
ll components=0;
for(int i=1;i<=n;i++){
    if(!vis[i]){
        dfs(adj,vis,i);
        components++;
    }
}
```
**Use case:** n=6, edges 1-2, 2-3, 4-5. dfs from 1 covers 1 2 3, from 4 covers 4 5, from 6 covers 6. So 3 components.

![three components](../../../images/graph-components.png)

To connect k components we need at least k-1 new edges.

If edges are added one by one and we ask in between, use [DSU](../DSU/Theory.md).
