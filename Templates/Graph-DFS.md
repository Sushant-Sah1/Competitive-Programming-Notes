# Graph DFS

In graphs there are cycles, so we need visited.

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

Fixed: the old one never made `vis[cur]=true`.
