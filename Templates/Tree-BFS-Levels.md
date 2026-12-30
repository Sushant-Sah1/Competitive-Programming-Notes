# Tree BFS With Levels

`v[l]` has all the nodes of level l (root is level 0).

```cpp
vector<vector<ll>> bfs(vector<vector<ll>>&adj,ll root){
    queue<vector<ll>>q;
    vector<vector<ll>>v;
    v.push_back({root});
    q.push({root,-1,0});
    while(!q.empty()){
        vector<ll>x=q.front();
        q.pop();
        ll node=x[0],par=x[1],l=x[2];
        for(auto i:adj[node]){
            if(i!=par){
                if(l+2>v.size()){
                    v.push_back({i});
                }else{
                    v[l+1].push_back(i);
                }
                q.push({i,node,l+1});
            }
        }
    }
    return v;
}
```
