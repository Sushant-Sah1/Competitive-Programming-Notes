# Tree BFS

```cpp
void bfs(vector<vector<ll>>&adj,ll root){
    queue<pair<ll,ll>>q;
    q.push({root,-1});
    while(!q.empty()){
        auto [node,par]=q.front();
        q.pop();
        for(auto i:adj[node]){
            if(i!=par){
                q.push({i,node});
            }
        }
    }
}
```

Fixed: the old one used `cur` in place of `node`, so it never ended.
