# Connected Components

If the graph is not connected, go through each node and if not visited, traverse it.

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
