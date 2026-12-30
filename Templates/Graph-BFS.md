# Graph BFS

```cpp
void bfs(vector<vector<ll>>&adj,vector<bool>&vis,ll cur){
    queue<ll>q;
    vis[cur]=true;
    q.push(cur);
    while(!q.empty()){
        ll x=q.front();
        q.pop();
        for(auto i:adj[x]){
            if(!vis[i]){
                vis[i]=true;
                q.push(i);
            }
        }
    }
}
```

Fixed: the old one used `adj[cur]`, it must be `adj[x]`.
